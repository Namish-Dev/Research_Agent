"""
tools/tavily_search.py – Web search via the Tavily API.

Returns a list of dicts with standardized keys for downstream consumption.
"""

from __future__ import annotations

from langchain_community.tools.tavily_search import TavilySearchResults
from tenacity import retry, wait_exponential, stop_after_attempt

import config


@retry(
    wait=wait_exponential(multiplier=1, min=2, max=10),
    stop=stop_after_attempt(3),
)
def search_tavily(query: str, max_results: int | None = None) -> list[dict]:
    """Search the web with Tavily and return a list of result dicts.

    Keys per dict:
        title, url, content, source
    """
    tool = TavilySearchResults(
        max_results=max_results or config.MAX_PAPERS_PER_QUERY,
        search_depth="advanced",
        tavily_api_key=config.TAVILY_API_KEY,
    )

    raw_results = tool.invoke(query)

    results: list[dict] = []
    for item in raw_results:
        results.append(
            {
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "content": item.get("content", ""),
                "source": "tavily",
            }
        )

    return results
