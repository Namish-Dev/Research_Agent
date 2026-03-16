"""
Small graph wiring file.

Right now the flow is just planner -> web_search -> summarizer.
"""

from langgraph.graph import StateGraph, START

from state import AgentState
from agents.planner import planner_node
from agents.web_search import web_search_node
from agents.summarizer import summarizer_node

# Build the graph in one place so the flow is easy to change later.
builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("web_search", web_search_node)
builder.add_node("summarizer", summarizer_node)

builder.add_edge(START, "planner")
builder.add_edge("planner", "web_search")
builder.add_edge("web_search", "summarizer")

# Compile once and import `graph` wherever I want to run it.
graph = builder.compile()
