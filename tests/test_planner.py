"""
tests/test_planner.py – Unit test for the planner node.

Mocks the OpenRouter LLM call and asserts the planner returns ≥5 validated
SubTask objects with all fields populated.
"""

import sys
import os
import json

import pytest

# Ensure the project root is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from unittest.mock import patch, MagicMock
from state import SubTask
from agents.planner import planner_node


# ── Fake OpenRouter LLM response ─────────────────────────────────────────────────
FAKE_SUBTASKS = [
    {
        "title": f"Sub-task {i}",
        "description": f"Detailed description for sub-task {i} covering key aspects.",
        "search_keywords": [f"keyword_{i}_a", f"keyword_{i}_b", f"keyword_{i}_c"],
        "priority": (i % 5) + 1,
    }
    for i in range(1, 7)  # 6 sub-tasks
]

FAKE_LLM_RESPONSE = json.dumps({"subtasks": FAKE_SUBTASKS})


# ── Tests ────────────────────────────────────────────────────────────────────

@patch("agents.planner._build_llm")
def test_planner_returns_at_least_5_subtasks(mock_build_llm):
    """Planner should return ≥5 SubTask objects from the mocked OpenRouter response."""
    # Set up the mock LLM
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_RESPONSE
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"topic": "Underwater object detection with YOLOv8"}
    result = planner_node(state)

    assert "subtasks" in result
    assert len(result["subtasks"]) >= 5


@patch("agents.planner._build_llm")
def test_planner_subtasks_are_validated_models(mock_build_llm):
    """Each returned sub-task should be a validated SubTask Pydantic model."""
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_RESPONSE
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"topic": "Transformer architectures for NLP"}
    result = planner_node(state)

    for task in result["subtasks"]:
        assert isinstance(task, SubTask), f"Expected SubTask, got {type(task)}"


@patch("agents.planner._build_llm")
def test_planner_subtask_fields_populated(mock_build_llm):
    """Every SubTask must have all four fields non-empty."""
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = FAKE_LLM_RESPONSE
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"topic": "Reinforcement learning for robotics"}
    result = planner_node(state)

    for task in result["subtasks"]:
        assert task.title, "title must not be empty"
        assert task.description, "description must not be empty"
        assert len(task.search_keywords) == 3, "search_keywords must have exactly 3 items"
        assert all(kw for kw in task.search_keywords), "each keyword must be non-empty"
        assert 1 <= task.priority <= 5, f"priority {task.priority} out of range"


@patch("agents.planner._build_llm")
def test_planner_handles_markdown_fenced_response(mock_build_llm):
    """Planner should strip ```json fences if the model wraps them."""
    fenced = f"```json\n{FAKE_LLM_RESPONSE}\n```"
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = fenced
    mock_llm.invoke.return_value = mock_response
    mock_build_llm.return_value = mock_llm

    state = {"topic": "Federated learning for healthcare"}
    result = planner_node(state)

    assert len(result["subtasks"]) >= 5
