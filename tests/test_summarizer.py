"""
tests/test_summarizer.py – Unit tests for the summarizer agent.

Mocks the Gemini LLM and PDF reader so tests run fully offline.
"""

import sys
import os
import json

import pytest

# Ensure the project root is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch, MagicMock
from agents.summarizer import summarizer_node, _extract_dois
from state import PaperInsight


# ── Fake LLM responses ──────────────────────────────────────────────────────

FAKE_MAP_SUMMARY = "This paper proposes a novel approach using YOLOv8 for underwater object detection achieving 0.87 mAP on the RUOD dataset."

FAKE_REDUCE_RESPONSE = json.dumps({
    "title": "YOLOv8 for Underwater Detection",
    "authors": ["Alice", "Bob"],
    "year": "2023",
    "abstract_summary": "A novel YOLOv8-based method for underwater object detection.",
    "methodology": "Fine-tuned YOLOv8 with underwater-specific data augmentation.",
    "key_results": "Achieved 0.87 mAP on RUOD benchmark.",
    "metrics": {"mAP": 0.87, "precision": 0.91},
    "limitations": "Limited to clear water conditions.",
    "datasets": ["RUOD", "UIEB"],
})

FAKE_PDF_CHUNKS = [
    "Abstract: This paper presents a novel approach to underwater object detection...",
    "Section 2: Methodology. We use YOLOv8 architecture with modifications...",
    "Section 3: Results. Our method achieves 10.1234/fake.doi.2023 mAP of 0.87...",
]


# ── Tests ────────────────────────────────────────────────────────────────────

@patch("agents.summarizer.read_pdf", return_value=FAKE_PDF_CHUNKS)
@patch("agents.summarizer._build_llm")
def test_summarizer_returns_valid_json(mock_build_llm, mock_read_pdf):
    """summarizer_node should return valid JSON list of PaperInsight dicts."""
    mock_llm = MagicMock()

    # First calls are map step (one per chunk), last call is reduce step
    map_response = MagicMock()
    map_response.content = FAKE_MAP_SUMMARY

    reduce_response = MagicMock()
    reduce_response.content = FAKE_REDUCE_RESPONSE

    # 3 map calls + 1 reduce call
    mock_llm.invoke.side_effect = [map_response, map_response, map_response, reduce_response]
    mock_build_llm.return_value = mock_llm

    state = {
        "papers": [
            {
                "title": "YOLOv8 Underwater",
                "authors": ["Alice", "Bob"],
                "abstract": "A novel approach...",
                "pdf_url": "https://arxiv.org/pdf/2301.00001v1",
                "published": "2023-01-01",
                "source": "arxiv",
            }
        ]
    }

    result = summarizer_node(state)

    assert "insights" in result
    parsed = json.loads(result["insights"])
    assert isinstance(parsed, list)
    assert len(parsed) == 1

    insight = parsed[0]
    assert insight["title"] == "YOLOv8 for Underwater Detection"
    assert insight["methodology"] != ""
    assert insight["source_url"] == "https://arxiv.org/pdf/2301.00001v1"


@patch("agents.summarizer._build_llm")
def test_summarizer_fallback_to_abstract(mock_build_llm):
    """Papers without pdf_url should be summarized from abstract/content."""
    mock_llm = MagicMock()

    map_response = MagicMock()
    map_response.content = FAKE_MAP_SUMMARY

    reduce_response = MagicMock()
    reduce_response.content = FAKE_REDUCE_RESPONSE

    # 1 map call (one chunk = abstract) + 1 reduce call
    mock_llm.invoke.side_effect = [map_response, reduce_response]
    mock_build_llm.return_value = mock_llm

    state = {
        "papers": [
            {
                "title": "Web Tutorial",
                "url": "https://example.com/tutorial",
                "content": "This tutorial covers underwater detection techniques...",
                "source": "tavily",
            }
        ]
    }

    result = summarizer_node(state)
    parsed = json.loads(result["insights"])
    assert len(parsed) == 1
    assert parsed[0]["source_url"] == "https://example.com/tutorial"


@patch("agents.summarizer._build_llm")
def test_summarizer_skips_empty_papers(mock_build_llm):
    """Papers with no abstract/content and no pdf_url should be skipped."""
    mock_llm = MagicMock()
    mock_build_llm.return_value = mock_llm

    state = {
        "papers": [
            {"title": "Empty", "source": "tavily", "url": "", "content": ""},
        ]
    }

    result = summarizer_node(state)
    parsed = json.loads(result["insights"])
    assert len(parsed) == 0


def test_doi_extraction():
    """_extract_dois should find DOIs in text."""
    text = """
    References:
    [1] Smith et al., 10.1234/journal.2023.001
    [2] Jones et al., 10.5678/conf-2022.45678
    [3] Not a DOI: 9.1234/fake
    """
    dois = _extract_dois(text)
    assert len(dois) == 2
    assert "10.1234/journal.2023.001" in dois
    assert "10.5678/conf-2022.45678" in dois


def test_doi_extraction_case_insensitive():
    """DOI regex should be case-insensitive."""
    text = "See 10.1000/ABC.DEF for details."
    dois = _extract_dois(text)
    assert len(dois) == 1


def test_paper_insight_model_validates():
    """PaperInsight should accept all required and optional fields."""
    insight = PaperInsight(
        title="Test Paper",
        authors=["A", "B"],
        year="2024",
        abstract_summary="Summary",
        methodology="Method",
        key_results="Results",
        metrics={"mAP": 0.9},
        limitations="None stated",
        datasets=["DS1"],
        citations=["10.1234/test"],
        source_url="https://example.com",
    )
    assert insight.title == "Test Paper"
    assert len(insight.authors) == 2
    assert insight.metrics["mAP"] == 0.9


def test_paper_insight_model_defaults():
    """PaperInsight should work with only title (everything else defaults)."""
    insight = PaperInsight(title="Minimal Paper")
    assert insight.authors == []
    assert insight.year == ""
    assert insight.metrics == {}
    assert insight.citations == []
