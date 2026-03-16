"""
Search step for the graph.

For each subtask I generate a couple of queries, search arXiv + Tavily,
then clean up the results before sending them to the summarizer.
"""

from __future__ import annotations

import asyncio
import json
import re
from urllib.parse import urlparse, urlunparse

import nest_asyncio
from langchain_core.messages import SystemMessage, HumanMessage

import config
from llm import build_llm
from tools.arxiv_search import search_arxiv
from tools.tavily_search import search_tavily

# Needed so `asyncio.run()` does not complain in notebook-like environments.
nest_asyncio.apply()

# Prompt for turning one subtask into a couple of search queries.
QUERY_GEN_PROMPT = """\
You are a search-query optimization expert.  Given a research sub-task with
its search keywords, generate exactly 2 optimized search queries that would
retrieve the most relevant academic papers and web resources.

Keep the queries tightly anchored to the original research topic and preserve
its domain-specific terms.  Avoid generic wording that could drift into
unrelated domains.

Return a JSON object with a single key "queries" whose value is a list of
exactly 2 strings.

Reply ONLY with valid JSON — no markdown fences, no commentary.
"""

STOPWORDS = {
    "about", "and", "are", "for", "from", "into", "its", "more", "that",
    "the", "their", "them", "this", "using", "with", "your",
}


def _build_llm():
    """Use the shared LLM config for query generation."""
    return build_llm(temperature=0.2)


def _extract_terms(text: str) -> set[str]:
    """Grab rough keyword tokens for a cheap relevance check."""
    return {
        token
        for token in re.findall(r"[a-zA-Z0-9][a-zA-Z0-9+.-]*", text.lower())
        if len(token) > 2 and token not in STOPWORDS and not token.isdigit()
    }


def _score_paper(paper: dict, topic_terms: set[str], subtask_terms: set[str]) -> int:
    """Cheap scoring: more topic/subtask overlap means more relevant."""
    paper_text = " ".join(
        str(paper.get(field, ""))
        for field in ("title", "abstract", "content")
    )
    paper_terms = _extract_terms(paper_text)
    title_terms = _extract_terms(paper.get("title", ""))

    topic_overlap = paper_terms & topic_terms
    if topic_terms and not topic_overlap:
        return -1

    subtask_overlap = paper_terms & subtask_terms
    title_overlap = title_terms & subtask_terms
    return (len(topic_overlap) * 5) + (len(title_overlap) * 3) + len(subtask_overlap)


def _build_query(parts: list[str], suffix: str = "") -> str:
    """Make a simple fallback query from repeated text chunks."""
    tokens: list[str] = []
    seen: set[str] = set()
    for part in parts:
        for token in re.split(r"\s+", part.strip()):
            clean = token.strip()
            lowered = clean.lower()
            if not clean or lowered in seen:
                continue
            seen.add(lowered)
            tokens.append(clean)
            if len(tokens) >= 14:
                break
        if len(tokens) >= 14:
            break

    query = " ".join(tokens)
    if suffix:
        query = f"{query} {suffix}".strip()
    return query.strip()


def _fallback_queries(topic: str, title: str, description: str, keywords: list[str]) -> list[str]:
    """If the LLM fails here, still give search something usable."""
    first = _build_query([topic, title, *keywords], "research paper")
    second = _build_query([topic, description, *keywords], "arxiv")
    queries = [query for query in (first, second) if query]

    # Keep this at 2 queries so the rest of the node behaves the same.
    if not queries:
        queries = [f"{topic} research paper", f"{topic} arxiv"]
    elif len(queries) == 1:
        queries.append(f"{queries[0]} arxiv")
    return queries[:2]


def _normalize_url(url: str) -> str:
    """Normalize URLs so duplicate links are easier to catch."""
    if not url:
        return ""
    parsed = urlparse(url)
    normalized = urlunparse((
        parsed.scheme.lower(),
        parsed.netloc.lower(),
        parsed.path.rstrip("/"),
        parsed.params,
        parsed.query,
        parsed.fragment,
    ))
    return normalized


def _generate_queries(llm, topic: str, subtask) -> list[str]:
    """Try LLM-generated queries first, then fall back to simple ones."""
    # This handles both real SubTask objects and plain dicts in tests.
    if hasattr(subtask, "title"):
        title = subtask.title
        description = subtask.description
        keywords = subtask.search_keywords
    else:
        title = subtask.get("title", "")
        description = subtask.get("description", "")
        keywords = subtask.get("search_keywords", [])

    human_msg = (
        f"Research topic: {topic}\n"
        f"Sub-task title: {title}\n"
        f"Sub-task description: {description}\n"
        f"Search keywords: {', '.join(keywords)}"
    )

    messages = [
        SystemMessage(content=QUERY_GEN_PROMPT),
        HumanMessage(content=human_msg),
    ]

    try:
        response = llm.invoke(messages)
        raw = response.content

        # Some models still wrap JSON in ```json ... ```
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1]
            raw = raw.rsplit("```", 1)[0]

        data = json.loads(raw)
        queries = data.get("queries", [])[:2]
        if queries:
            return queries
    except Exception:
        pass

    return _fallback_queries(topic, title, description, keywords)


async def _search_both(query: str) -> list[dict]:
    """Run both search tools for one query at the same time."""
    loop = asyncio.get_event_loop()

    arxiv_task = loop.run_in_executor(None, search_arxiv, query)
    tavily_task = loop.run_in_executor(None, search_tavily, query)

    arxiv_results, tavily_results = await asyncio.gather(
        arxiv_task, tavily_task, return_exceptions=True,
    )

    combined: list[dict] = []
    if isinstance(arxiv_results, list):
        combined.extend(arxiv_results)
    if isinstance(tavily_results, list):
        combined.extend(tavily_results)

    return combined


def _get_paper_url(paper: dict) -> str:
    """Pull out whichever URL field this result happens to use."""
    return paper.get("pdf_url") or paper.get("url") or ""


def _deduplicate(papers: list[dict]) -> list[dict]:
    """Drop duplicate URLs and keep the better-scored copy."""
    seen_by_url: dict[str, dict] = {}
    unique_without_urls: list[dict] = []

    for paper in papers:
        url = _normalize_url(_get_paper_url(paper))
        if not url:
            unique_without_urls.append(paper)
            continue

        existing = seen_by_url.get(url)
        if existing is None or paper.get("_relevance_score", 0) > existing.get("_relevance_score", 0):
            seen_by_url[url] = paper

    return unique_without_urls + list(seen_by_url.values())


def web_search_node(state: dict) -> dict:
    """Search for papers/pages for each subtask and keep the better matches."""
    subtasks = state.get("subtasks", [])
    topic = state.get("topic", "")

    llm = _build_llm()
    topic_terms = _extract_terms(topic)

    all_papers: list[dict] = []

    for subtask in subtasks:
        if hasattr(subtask, "title"):
            subtask_text = " ".join(
                [subtask.title, subtask.description, *subtask.search_keywords]
            )
        else:
            subtask_text = " ".join(
                [
                    subtask.get("title", ""),
                    subtask.get("description", ""),
                    *subtask.get("search_keywords", []),
                ]
            )
        subtask_terms = topic_terms | _extract_terms(subtask_text)

        # First turn the subtask into 2 search queries.
        queries = _generate_queries(llm, topic, subtask)

        # Then search both sources for each query.
        for query in queries:
            try:
                results = asyncio.run(_search_both(query))
                for paper in results:
                    enriched = dict(paper)
                    enriched["_relevance_score"] = _score_paper(enriched, topic_terms, subtask_terms)
                    if enriched["_relevance_score"] >= 0:
                        all_papers.append(enriched)
            except Exception:
                # If one query/search path dies, do not kill the whole run.
                continue

    # Clean up the full pile before handing it to the summarizer.
    deduplicated = _deduplicate(all_papers)
    ranked = sorted(
        deduplicated,
        key=lambda paper: (paper.get("_relevance_score", 0), paper.get("source") == "arxiv"),
        reverse=True,
    )

    trimmed: list[dict] = []
    for paper in ranked[: config.MAX_PAPERS_TOTAL]:
        clean = dict(paper)
        clean.pop("_relevance_score", None)
        trimmed.append(clean)

    return {"papers": trimmed}
