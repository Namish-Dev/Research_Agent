"""
tests/test_web_search.py – Unit tests for the web search agent.

Mocks both tool calls (arxiv, tavily) and the LLM call so tests
run offline.
"""

import sys
import os
import json

import pytest

# Ensure the project root is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch, MagicMock
from agents.web_search import web_search_node, _normalize_url, _deduplicate
from state import SubTask


# ── Fixtures ─────────────────────────────────────────────────────────────────

FAKE_ARXIV_RESULTS = [
    {
        "title": "YOLOv8 for Underwater Detection",
        "authors": ["Alice", "Bob"],
        "abstract": "We propose a method...",
        "pdf_url": "https://arxiv.org/pdf/2301.00001v1",
        "published": "2023-01-01T00:00:00",
        "source": "arxiv",
    },
    {
        "title": "Deep Sea Object Recognition",
        "authors": ["Charlie"],
        "abstract": "A survey of techniques...",
        "pdf_url": "https://arxiv.org/pdf/2301.00002v1",
        "published": "2023-02-15T00:00:00",
        "source": "arxiv",
    },
]

FAKE_TAVILY_RESULTS = [
    {
        "title": "Underwater Detection Blog",
        "url": "https://example.com/underwater-detection",
        "content": "An overview of underwater detection techniques...",
        "source": "tavily",
    },
    {
        "title": "YOLOv8 Tutorial",
        "url": "https://example.com/yolov8-tutorial/",
        "content": "Step-by-step guide...",
        "source": "tavily",
    },
]

FAKE_LLM_QUERIES = json.dumps({"queries": ["underwater YOLOv8 detection", "marine object recognition deep learning"]})

FAKE_SUBTASKS = [
    SubTask(
        title="Literature Review",
        description="Review existing papers on underwater detection",
        search_keywords=["underwater detection", "YOLOv8", "marine objects"],
        priority=1,
    ),
    SubTask(
        title="Model Architecture",
        description="Explore model architectures for underwater scenarios",
        search_keywords=["object detection architecture", "underwater CNN", "YOLOv8 variants"],
        priority=2,
    ),
]


# ── Tests ────────────────────────────────────────────────────────────────────

@patch("agents.web_search.search_tavily", return_value=FAKE_TAVILY_RESULTS)
@patch("agents.web_search.search_arxiv", return_value=FAKE_ARXIV_RESULTS)
@patch("agents.web_search._build_llm")
def test_web_search_returns_papers(mock_build_llm, mock_arxiv, mock_tavily):
    """web_search_node should return papers from both sources."""
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_QUERIES
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"subtasks": FAKE_SUBTASKS[:1]}  # Use 1 subtask
    result = web_search_node(state)

    assert "papers" in result
    assert len(result["papers"]) > 0

    sources = {p["source"] for p in result["papers"]}
    assert "arxiv" in sources
    assert "tavily" in sources


@patch("agents.web_search.search_tavily", return_value=FAKE_TAVILY_RESULTS)
@patch("agents.web_search.search_arxiv", return_value=FAKE_ARXIV_RESULTS)
@patch("agents.web_search._build_llm")
def test_web_search_correct_keys(mock_build_llm, mock_arxiv, mock_tavily):
    """Papers should have correct keys per source type."""
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_QUERIES
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"subtasks": FAKE_SUBTASKS[:1]}
    result = web_search_node(state)

    for paper in result["papers"]:
        if paper["source"] == "arxiv":
            assert "title" in paper
            assert "authors" in paper
            assert "abstract" in paper
            assert "pdf_url" in paper
            assert "published" in paper
        elif paper["source"] == "tavily":
            assert "title" in paper
            assert "url" in paper
            assert "content" in paper


@patch("agents.web_search.search_tavily")
@patch("agents.web_search.search_arxiv")
@patch("agents.web_search._build_llm")
def test_web_search_deduplicates_by_url(mock_build_llm, mock_arxiv, mock_tavily):
    """Duplicate URLs (normalized) should appear only once in results."""
    # Both tools return papers with the same URL (one with trailing slash)
    duplicate_arxiv = [
        {
            "title": "Paper A",
            "authors": ["Alice"],
            "abstract": "Abstract A",
            "pdf_url": "https://arxiv.org/pdf/2301.00001v1",
            "published": "2023-01-01T00:00:00",
            "source": "arxiv",
        },
    ]
    duplicate_arxiv_2 = [
        {
            "title": "Paper A Duplicate",
            "authors": ["Alice"],
            "abstract": "Abstract A again",
            "pdf_url": "https://ARXIV.org/pdf/2301.00001v1/",  # same URL, different case + trailing slash
            "published": "2023-01-01T00:00:00",
            "source": "arxiv",
        },
    ]

    # First query returns original, second returns duplicate
    mock_arxiv.side_effect = [duplicate_arxiv, duplicate_arxiv_2]
    mock_tavily.side_effect = [[], []]  # No tavily results

    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_QUERIES
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"subtasks": FAKE_SUBTASKS[:1]}
    result = web_search_node(state)

    # Should have only 1 paper (the duplicate is removed)
    urls = [p.get("pdf_url", p.get("url", "")) for p in result["papers"]]
    normalized = [_normalize_url(u) for u in urls if u]
    assert len(normalized) == len(set(normalized)), (
        f"Duplicate URLs found after dedup: {normalized}"
    )


@patch("agents.web_search.search_tavily", return_value=FAKE_TAVILY_RESULTS)
@patch("agents.web_search.search_arxiv", return_value=FAKE_ARXIV_RESULTS)
@patch("agents.web_search._build_llm")
def test_web_search_calls_both_tools(mock_build_llm, mock_arxiv, mock_tavily):
    """Both search tools should be called for each generated query."""
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_QUERIES
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"subtasks": FAKE_SUBTASKS[:1]}  # 1 subtask → 2 queries
    web_search_node(state)

    assert mock_arxiv.call_count == 2, f"arxiv called {mock_arxiv.call_count} times, expected 2"
    assert mock_tavily.call_count == 2, f"tavily called {mock_tavily.call_count} times, expected 2"


def test_normalize_url_strips_trailing_slash():
    """_normalize_url should strip trailing / and lowercase domain."""
    assert _normalize_url("https://Example.COM/path/") == "https://example.com/path"
    assert _normalize_url("HTTPS://Arxiv.ORG/pdf/123/") == "https://arxiv.org/pdf/123"


def test_normalize_url_handles_empty():
    """_normalize_url should return empty string for empty input."""
    assert _normalize_url("") == ""


def test_deduplicate_removes_exact_duplicates():
    """_deduplicate should remove papers with identical normalized URLs."""
    papers = [
        {"title": "A", "pdf_url": "https://arxiv.org/pdf/001", "source": "arxiv"},
        {"title": "A dup", "pdf_url": "https://ARXIV.org/pdf/001/", "source": "arxiv"},
        {"title": "B", "url": "https://example.com/b", "source": "tavily"},
    ]
    result = _deduplicate(papers)
    assert len(result) == 2


@patch("agents.web_search.search_tavily", return_value=[])
@patch("agents.web_search.search_arxiv")
@patch("agents.web_search._build_llm")
def test_web_search_filters_domain_drift(mock_build_llm, mock_arxiv, mock_tavily):
    """Results that do not mention the topic at all should be filtered out."""
    mock_arxiv.return_value = [
        {
            "title": "The RSNA Lumbar Degenerative Imaging Spine Classification Dataset",
            "authors": ["Medical Author"],
            "abstract": "A lumbar MRI dataset for degenerative spine classification.",
            "pdf_url": "https://arxiv.org/pdf/1111.11111v1",
            "published": "2024-01-01T00:00:00",
            "source": "arxiv",
        },
        {
            "title": "Underwater YOLOv8 Detection",
            "authors": ["Marine Author"],
            "abstract": "An underwater object detection method for sea life imagery.",
            "pdf_url": "https://arxiv.org/pdf/2222.22222v1",
            "published": "2024-01-02T00:00:00",
            "source": "arxiv",
        },
    ]

    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_QUERIES
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"topic": "Underwater sea life detection with YOLOv8", "subtasks": FAKE_SUBTASKS[:1]}
    result = web_search_node(state)

    titles = {paper["title"] for paper in result["papers"]}
    assert "Underwater YOLOv8 Detection" in titles
    assert "The RSNA Lumbar Degenerative Imaging Spine Classification Dataset" not in titles


@patch("agents.web_search.search_tavily", return_value=FAKE_TAVILY_RESULTS)
@patch("agents.web_search.search_arxiv", return_value=FAKE_ARXIV_RESULTS)
@patch("agents.web_search._build_llm")
def test_web_search_falls_back_when_llm_errors(mock_build_llm, mock_arxiv, mock_tavily):
    """If query generation is rate-limited, web search should still proceed."""
    mock_llm = MagicMock()
    mock_llm.invoke.side_effect = RuntimeError("429 provider rate limit")
    mock_build_llm.return_value = mock_llm

    state = {
        "topic": "Underwater sea life detection with YOLOv8",
        "subtasks": FAKE_SUBTASKS[:1],
    }
    result = web_search_node(state)

    assert len(result["papers"]) > 0
    assert mock_arxiv.call_count == 2
    assert mock_tavily.call_count == 2
