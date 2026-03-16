"""
Summarizer step for the graph.

This does a simple map/reduce pass over each paper:
- summarize chunks first
- then merge them into one structured result
"""

from __future__ import annotations

import json
import re
import time
import logging

from langchain_core.messages import SystemMessage, HumanMessage

import config
from llm import build_llm
from state import PaperInsight
from tools.pdf_reader import read_pdf

logger = logging.getLogger(__name__)

# Small pause between LLM calls so I do not hammer the provider.
API_CALL_DELAY: float = 4.0

# Just a basic DOI grabber for references / extracted text.
DOI_PATTERN = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)

# Prompt for chunk-level summaries.
MAP_PROMPT = """\
You are a research paper analyst.  Given a chunk of a research paper, produce
a concise summary that captures:
  - Key claims and findings
  - Methodology details
  - Any metrics or quantitative results
  - Datasets mentioned

Reply with a plain-text summary (no JSON, no markdown fences).
"""

REDUCE_PROMPT = """\
You are a research synthesis expert.  You are given multiple chunk summaries
from a single paper plus some metadata.  Produce a single JSON object with
exactly these keys:

  title            – string
  authors          – list of strings
  year             – string (e.g. "2023")
  abstract_summary – string (concise summary of the abstract / paper)
  methodology      – string (key methodology)
  key_results      – string (main findings)
  metrics          – object / dict (reported performance metrics, e.g. {"mAP": 0.85})
  limitations      – string
  datasets         – list of strings (dataset names)

Reply ONLY with valid JSON — no markdown fences, no commentary.
"""


def _build_llm():
    """Use the shared LLM config for summarization."""
    return build_llm(temperature=0.2)


def _call_llm_with_retry(llm, messages, max_retries: int = 3) -> str:
    """Retry a few times if the provider rate-limits me."""
    for attempt in range(max_retries):
        try:
            time.sleep(API_CALL_DELAY)
            response = llm.invoke(messages)
            return response.content
        except Exception as e:
            error_str = str(e)
            if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                wait_time = (attempt + 1) * 15
                logger.warning(
                    "Rate limited (attempt %d/%d). Waiting %ds...",
                    attempt + 1, max_retries, wait_time,
                )
                time.sleep(wait_time)
            else:
                raise
    raise RuntimeError(f"Failed after {max_retries} retries due to rate limiting")


def _extract_dois(text: str) -> list[str]:
    """Pull out any DOI-looking strings from the text."""
    return list(set(DOI_PATTERN.findall(text)))


def _map_summarize(llm, chunks: list[str]) -> list[str]:
    """Summarize each chunk on its own."""
    summaries: list[str] = []
    for i, chunk in enumerate(chunks):
        logger.info("  Summarizing chunk %d/%d ...", i + 1, len(chunks))
        messages = [
            SystemMessage(content=MAP_PROMPT),
            HumanMessage(content=chunk),
        ]
        try:
            content = _call_llm_with_retry(llm, messages)
            summaries.append(content)
        except Exception as e:
            logger.warning("Chunk summarization failed: %s", e)
            summaries.append("")
    return summaries


def _reduce_synthesize(
    llm,
    chunk_summaries: list[str],
    paper_meta: dict,
    dois: list[str],
) -> PaperInsight:
    """Merge the chunk summaries into one structured paper summary."""
    combined = "\n\n---\n\n".join(s for s in chunk_summaries if s)

    meta_str = (
        f"Title: {paper_meta.get('title', 'Unknown')}\n"
        f"Authors: {paper_meta.get('authors', [])}\n"
        f"Published: {paper_meta.get('published', 'Unknown')}\n"
        f"Source URL: {paper_meta.get('pdf_url') or paper_meta.get('url', '')}"
    )

    messages = [
        SystemMessage(content=REDUCE_PROMPT),
        HumanMessage(content=f"Paper metadata:\n{meta_str}\n\nChunk summaries:\n{combined}"),
    ]

    raw = _call_llm_with_retry(llm, messages)

    # Some models still wrap JSON in code fences.
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0]

    data = json.loads(raw)

    # Fill in a couple of fields myself instead of asking the model for them.
    data["citations"] = dois
    data["source_url"] = paper_meta.get("pdf_url") or paper_meta.get("url", "")

    return PaperInsight(**data)


def _summarize_paper(llm, paper: dict) -> PaperInsight | None:
    """Summarize one paper, using the PDF when I have it."""
    source_url = paper.get("pdf_url") or paper.get("url", "")

    # Prefer the PDF because it usually has more detail than the abstract.
    chunks: list[str] = []
    full_text = ""

    if paper.get("pdf_url"):
        try:
            chunks = read_pdf(paper["pdf_url"])
            chunks = chunks[: config.MAX_PDF_CHUNKS]
            full_text = "\n".join(chunks)
        except Exception as e:
            logger.warning("PDF read failed for %s: %s", paper.get("title", "?"), e)

    # If PDF extraction fails, fall back to abstract or page content.
    if not chunks:
        text = paper.get("abstract") or paper.get("content") or ""
        if not text.strip():
            return None
        chunks = [text]
        full_text = text

    # DOIs are cheap to grab here once the text is in memory.
    dois = _extract_dois(full_text)

    # First pass over the chunks.
    chunk_summaries = _map_summarize(llm, chunks)

    # Then merge them into one final summary object.
    try:
        insight = _reduce_synthesize(llm, chunk_summaries, paper, dois)
        return insight
    except Exception as e:
        logger.warning("Reduce step failed for %s: %s", paper.get("title", "?"), e)
        return None


def summarizer_node(state: dict) -> dict:
    """Summarize the selected papers and store the result as JSON text."""
    papers = state.get("papers", [])[: config.MAX_PAPERS_TOTAL]
    llm = _build_llm()

    insights: list[PaperInsight] = []
    total = len(papers)

    for idx, paper in enumerate(papers, 1):
        logger.info("Processing paper %d/%d: %s", idx, total, paper.get("title", "?"))
        print(f"  [{idx}/{total}] Summarizing: {paper.get('title', '?')[:60]}...")
        insight = _summarize_paper(llm, paper)
        if insight is not None:
            insights.append(insight)

    # Keeping this as a JSON string in state keeps the output easy to dump later.
    serialized = json.dumps(
        [insight.model_dump() for insight in insights],
        indent=2,
        ensure_ascii=False,
    )

    return {"insights": serialized}
