"""
main.py – Simple entry point to run the research agent graph.
Saves results to a readable markdown file.
"""

from graph import graph


def run_research(topic: str):
    print(f"\n  Starting research on: {topic}\n")

    # Initializing the state
    initial_state = {
        "topic": topic,
        "subtasks": [],
        "papers": [],
        "insights": "",
        "experiment_plan": "",
        "code_stubs": "",
        "critique": [],
        "revision_count": 0,
        "messages": [],
    }

    
    print("  Running graph... (this may take a minute)")
    result = graph.invoke(initial_state)

    #Markdown
    lines = []
    lines.append(f"# Research Results: {topic}\n")

    # Subtasks
    lines.append(f"## Subtasks ({len(result['subtasks'])} generated)\n")
    for i, task in enumerate(result["subtasks"], 1):
        lines.append(f"### {i}. {task.title}  (Priority {task.priority})\n")
        lines.append(f"{task.description}\n")
        lines.append(f"**Keywords:** {', '.join(task.search_keywords)}\n")
        lines.append("---\n")

    # Papers
    papers = result.get("papers", [])
    arxiv_papers = [p for p in papers if p.get("source") == "arxiv"]
    tavily_papers = [p for p in papers if p.get("source") == "tavily"]

    lines.append(f"## Papers Found ({len(papers)} total)\n")
    lines.append(f"- **arXiv:** {len(arxiv_papers)}")
    lines.append(f"- **Tavily:** {len(tavily_papers)}\n")

    for i, paper in enumerate(papers, 1):
        source = paper.get("source", "unknown").upper()
        title = paper.get("title", "No title")
        url = paper.get("pdf_url") or paper.get("url", "No URL")

        lines.append(f"### {i}. [{source}] {title}\n")
        lines.append(f"**URL:** {url}\n")

        if paper.get("authors"):
            lines.append(f"**Authors:** {', '.join(paper['authors'])}\n")

        if paper.get("published"):
            lines.append(f"**Published:** {paper['published']}\n")

        snippet = paper.get("abstract") or paper.get("content") or ""
        if snippet:
            lines.append(f"**Abstract/Content:**\n\n{snippet}\n")

        lines.append("---\n")

    # Insights (from summarizer)
    import json
    insights_raw = result.get("insights", "")
    if insights_raw:
        try:
            insights = json.loads(insights_raw)
        except json.JSONDecodeError:
            insights = []
    else:
        insights = []

    lines.append(f"## Paper Insights ({len(insights)} analyzed)\n")

    for i, insight in enumerate(insights, 1):
        lines.append(f"### {i}. {insight.get('title', 'Untitled')}\n")

        if insight.get("authors"):
            lines.append(f"**Authors:** {', '.join(insight['authors'])}\n")
        if insight.get("year"):
            lines.append(f"**Year:** {insight['year']}\n")
        if insight.get("source_url"):
            lines.append(f"**Source:** {insight['source_url']}\n")

        if insight.get("abstract_summary"):
            lines.append(f"#### Summary\n\n{insight['abstract_summary']}\n")

        if insight.get("methodology"):
            lines.append(f"#### Methodology\n\n{insight['methodology']}\n")

        if insight.get("key_results"):
            lines.append(f"#### Key Results\n\n{insight['key_results']}\n")

        if insight.get("metrics"):
            lines.append("#### Metrics\n")
            for k, v in insight["metrics"].items():
                lines.append(f"- **{k}:** {v}")
            lines.append("")

        if insight.get("datasets"):
            lines.append(f"**Datasets:** {', '.join(insight['datasets'])}\n")

        if insight.get("limitations"):
            lines.append(f"#### Limitations\n\n{insight['limitations']}\n")

        if insight.get("citations"):
            lines.append("#### DOIs / References\n")
            for doi in insight["citations"]:
                lines.append(f"- `{doi}`")
            lines.append("")

        lines.append("---\n")

    # Write to file
    output_path = "research_results.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\n  Done! Results saved to: {output_path}")
    print(f"  Subtasks: {len(result['subtasks'])}  |  Papers: {len(papers)}  |  Insights: {len(insights)}")


if __name__ == "__main__":
    sample_topic = "Underwater sea life detection with YOLOv8"
    run_research(sample_topic)
