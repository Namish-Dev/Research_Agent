"""
tests/test_graph.py – Phase 01 smoke test.

Verifies that:
  1. The graph module can be imported without errors.
  2. The compiled graph object is not None.
  3. The graph exposes the expected LangGraph Pregel interface.
"""

import sys
import os

# Ensure the project root is on the path so `graph` and `state` are importable
# when pytest is run from any working directory.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_graph_compiles():
    """Import graph.py and assert the compiled app object exists."""
    from graph import graph  

    assert graph is not None, "graph.compile() returned None"


def test_graph_has_pregel_interface():
    """The compiled graph should expose an `invoke` method (Pregel runtime)."""
    from graph import graph  

    assert callable(getattr(graph, "invoke", None)), (
        "Compiled graph does not expose an `invoke` callable"
    )


def test_state_schema_fields():
    """AgentState TypedDict should declare all required keys."""
    from state import AgentState

    required_keys = {
        "topic",
        "subtasks",
        "papers",
        "insights",
        "experiment_plan",
        "code_stubs",
        "critique",
        "revision_count",
        "messages",
    }
    declared_keys = set(AgentState.__annotations__.keys())
    missing = required_keys - declared_keys
    assert not missing, f"AgentState is missing fields: {missing}"
