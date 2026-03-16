"""
tools/arxiv_search.py – Search arXiv for academic papers.

Returns a list of dicts with standardized keys so the rest of the pipeline
doesn't need to know about the arxiv library internals.
"""

from __future__ import annotations

import arxiv
from tenacity import retry, wait_exponential, stop_after_attempt

import config


@retry(
    wait=wait_exponential(multiplier=1, min=2, max=10),
    stop=stop_after_attempt(3),
)
def search_arxiv(query: str, max_results: int | None = None) -> list[dict]:
    """Search arXiv and return a list of paper metadata dicts.

    Keys per dict:
        title, authors, abstract, pdf_url, published, source
    """
    limit = max_results or config.MAX_PAPERS_PER_QUERY
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=limit,
        sort_by=arxiv.SortCriterion.Relevance,
    )

    results: list[dict] = []
    for paper in client.results(search):
        results.append(
            {
                "title": paper.title,
                "authors": [a.name for a in paper.authors],
                "abstract": paper.summary,
                "pdf_url": paper.pdf_url,
                "published": paper.published.isoformat(),
                "source": "arxiv",
            }
        )

    return results
