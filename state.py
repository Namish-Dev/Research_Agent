"""
Shared state for the graph.

Note to self: list fields use `Annotated[..., operator.add]` so LangGraph
appends results instead of replacing whatever was already there.
"""

import operator
from typing import Annotated, List
from typing_extensions import TypedDict

from pydantic import BaseModel, Field


class SubTask(BaseModel):
    """One subtask coming out of the planner."""

    title: str = Field(..., description="Short title of the sub-task")
    description: str = Field(..., description="What this sub-task involves")
    search_keywords: List[str] = Field(
        ..., min_length=3, max_length=3,
        description="Exactly 3 search keywords for paper retrieval",
    )
    priority: int = Field(..., ge=1, le=5, description="Priority 1 (highest) to 5 (lowest)")


class PaperInsight(BaseModel):
    """Final structured summary for one paper."""

    title: str = Field(..., description="Paper title")
    authors: List[str] = Field(default_factory=list, description="List of author names")
    year: str = Field(default="", description="Publication year")
    abstract_summary: str = Field(default="", description="Concise summary of the abstract")
    methodology: str = Field(default="", description="Key methodology described")
    key_results: str = Field(default="", description="Main findings / results")
    metrics: dict = Field(default_factory=dict, description="Performance metrics reported")
    limitations: str = Field(default="", description="Stated limitations")
    datasets: List[str] = Field(default_factory=list, description="Datasets used")
    citations: List[str] = Field(default_factory=list, description="DOIs / references extracted")
    source_url: str = Field(default="", description="URL or pdf_url of the paper")


class AgentState(TypedDict):
    """Shared state that moves through the graph."""

    # Original topic from the user.
    topic: str

    # Planner output.
    subtasks: Annotated[list, operator.add]

    # Search results before summarizing.
    papers: Annotated[list, operator.add]

    # Final paper summaries as JSON text.
    insights: str

    # Keeping this around in case I add a planning/report step later.
    experiment_plan: str

    # Same idea here for future code output.
    code_stubs: str

    # Placeholder if I add a revision / critic loop later.
    critique: Annotated[list, operator.add]

    # Tracks how many revision rounds happened.
    revision_count: int

    # Message history if I ever lean harder on LangChain message passing.
    messages: Annotated[list, operator.add]
