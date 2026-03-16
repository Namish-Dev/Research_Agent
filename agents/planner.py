"""
Planner step for the graph.

Takes the user topic, asks the model for a few concrete subtasks, then
validates the shape before passing them forward.
"""

import json
from langchain_core.messages import SystemMessage, HumanMessage

from llm import build_llm
from state import SubTask

# Prompt for turning one big topic into smaller research tasks.
PLANNER_SYSTEM_PROMPT = """\
You are a senior ML research planner.  Given a research topic, decompose it
into **5 to 8 concrete sub-tasks** that a research team should tackle.

Return a JSON object with a single key "subtasks" whose value is a list.
Each element must have exactly these fields:
  • title        – short name of the sub-task  (string)
  • description  – one-paragraph explanation   (string)
  • search_keywords – exactly 3 search terms for academic paper retrieval (list of 3 strings)
  • priority     – integer 1 (most critical) to 5 (least critical)

Reply ONLY with valid JSON — no markdown fences, no commentary.
"""


def _build_llm():
    """Tiny helper so this node uses the shared LLM config."""
    return build_llm(temperature=0.3)


def planner_node(state: dict) -> dict:
    """Read the topic from state and return validated subtasks."""
    topic: str = state["topic"]

    llm = _build_llm()

    messages = [
        SystemMessage(content=PLANNER_SYSTEM_PROMPT),
        HumanMessage(content=f"Research topic: {topic}"),
    ]

    response = llm.invoke(messages)

    # Model should return JSON, but sometimes it wraps it in fences.
    raw = response.content
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        raw = raw.rsplit("```", 1)[0]

    data = json.loads(raw)
    subtask_dicts = data.get("subtasks", data if isinstance(data, list) else [])

    # Run each item through the Pydantic model so bad output fails early.
    validated: list[SubTask] = [SubTask(**item) for item in subtask_dicts]

    return {"subtasks": validated}
