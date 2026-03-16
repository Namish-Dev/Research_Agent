# LLM Summarization App

This repository is a beginner-friendly example of an LLM-based summarization pipeline.
You give it a topic, it breaks the topic into smaller research tasks, searches for relevant sources,
summarizes the results, and writes a final report to a Markdown file.

The current implementation is a command-line app with in-memory workflow state and file-based output.
In a larger production system, the same ideas would usually sit behind a web UI, a database, and a job queue.

## 1. High-Level Overview

### Purpose

The goal of this app is to turn a broad user question into a structured research summary.

Example:

```text
User topic -> "Underwater sea life detection with YOLOv8"
```

The app then:

1. Splits the topic into smaller sub-tasks.
2. Generates search queries for each sub-task.
3. Searches for relevant papers and web pages.
4. Reads PDFs when available.
5. Summarizes the sources with an LLM.
6. Saves the final result to `research_results.md`.

### Main Components

- `main.py`
  Entry point. Starts the run and writes the final report.
- `graph.py`
  Connects the workflow steps together.
- `agents/planner.py`
  Uses the LLM to create structured sub-tasks.
- `agents/web_search.py`
  Generates search queries, calls search tools, filters and ranks results.
- `agents/summarizer.py`
  Summarizes papers and creates structured insights.
- `tools/arxiv_search.py`
  Searches arXiv.
- `tools/tavily_search.py`
  Searches the web using Tavily.
- `tools/pdf_reader.py`
  Downloads PDFs, extracts text, and splits text into chunks.
- `llm.py`
  Shared LLM wrapper for OpenRouter via the official OpenAI Python client.
- `state.py`
  Defines the shared data structures used between workflow steps.

### Workflow From Input to Summary

```text
User topic
  |
  v
Planner
  |
  v
Web Search
  |
  v
Summarizer
  |
  v
Markdown report
```

## 2. Architecture Diagram Description

Think of the app as four layers.

### Current Simplified Architecture

```text
[Frontend / Input]
  CLI function in main.py
        |
        v
[Backend / Workflow]
  LangGraph state machine
  - planner
  - web_search
  - summarizer
        |
        v
[LLM Wrapper]
  llm.py
  OpenRouter -> model call -> response
        |
        v
[Storage]
  In-memory state during run
  Markdown file at the end
```

### Production-Style Architecture

The current repo does not yet include a browser frontend, database, or job queue, but this is where they fit:

```text
[Frontend / Input]
  Web form / REST API / CLI
        |
        v
[Backend API]
  Validates request
  Creates a job
        |
        v
[Job Queue]  (optional future step)
  Celery / RQ / background worker
        |
        v
[LLM Workflow Engine]
  planner -> search -> summarizer
        |
        v
[Storage]
  DB for jobs, prompts, summaries, metadata
  Object store for PDFs
  Vector DB for retrieval (optional)
```

### Data Flow in Simple Terms

1. The user submits a topic.
2. The topic becomes the initial workflow state.
3. The planner turns the topic into structured sub-tasks.
4. The search step turns each sub-task into search queries and fetches sources.
5. The summarizer reads source text and generates structured paper summaries.
6. The final report is written to disk.

### State Transitions in Simple Terms

```text
idle -> planning -> searching -> summarizing -> completed
                   \-> failed
```

## 3. How the LLM Is Invoked

### LLM Provider

The current app uses:

- OpenRouter as the model gateway
- The official `openai` Python client for requests
- A shared wrapper in `llm.py`

### Prompt Design

Each workflow step has its own prompt:

- Planner prompt
  Ask for 5 to 8 sub-tasks in strict JSON format.
- Query-generation prompt
  Ask for 2 focused search queries per sub-task.
- Map summarization prompt
  Ask for a plain-language summary of one text chunk.
- Reduce summarization prompt
  Ask for one structured JSON summary of the whole paper.

This is a common LLM pattern:

```text
System prompt = rules
Human prompt  = task-specific input
Model output  = structured or plain-text response
```

### Chaining of Calls

The app uses multiple LLM calls, not just one:

1. One planner call for the whole topic.
2. One query-generation call per sub-task.
3. One summarization call per paper chunk.
4. One reduce call per paper.

This is why summarization can be the most expensive step.

### Handling Responses

The app expects either:

- JSON for planning and final synthesis
- Plain text for chunk-level summaries

The code strips Markdown code fences when needed, then parses JSON safely.

Example pattern:

```python
response = llm.invoke(messages)
raw = response.content

if raw.startswith("```"):
    raw = raw.split("\n", 1)[1]
    raw = raw.rsplit("```", 1)[0]
```

### Error Handling

The app has several safety layers:

- Retry and backoff inside `llm.py`
- Optional fallback models via environment variables
- Retry in `summarizer.py` for rate limits
- Deterministic fallback search queries in `web_search.py` if the query-generation LLM call fails
- Search-tool retries in `arxiv_search.py` and `tavily_search.py`

## 4. Data Models and Storage

### What Is Saved Today

The current implementation saves:

- Final human-readable report in `research_results.md`

It keeps these in memory during the run:

- The original topic
- Generated sub-tasks
- Raw paper metadata
- Structured paper insights
- Intermediate prompts and responses in code flow, but not permanently stored

### Core Data Models

The main structured models live in `state.py`.

#### `SubTask`

```python
{
  "title": "Literature Review",
  "description": "Review existing work on the topic",
  "search_keywords": ["keyword1", "keyword2", "keyword3"],
  "priority": 1
}
```

#### `PaperInsight`

```python
{
  "title": "Paper Title",
  "authors": ["Author A", "Author B"],
  "year": "2024",
  "abstract_summary": "Short summary",
  "methodology": "How the paper works",
  "key_results": "Main findings",
  "metrics": {"mAP": 0.87},
  "limitations": "Known weaknesses",
  "datasets": ["Dataset A"],
  "citations": ["10.xxxx/abcd"],
  "source_url": "https://..."
}
```

#### `AgentState`

The workflow state contains:

- `topic`
- `subtasks`
- `papers`
- `insights`
- `experiment_plan`
- `code_stubs`
- `critique`
- `revision_count`
- `messages`

### Storage Model Today

Today, storage is simple:

```text
During run:
  in-memory Python dictionaries and Pydantic models

After run:
  research_results.md
```

### Database Schema Overview

There is no database schema implemented yet in this repo.

If you later add one, a simple beginner-friendly schema could look like this:

```text
jobs
- id
- user_query
- status
- created_at
- finished_at

subtasks
- id
- job_id
- title
- description
- priority

sources
- id
- job_id
- title
- url
- source_type
- metadata_json

summaries
- id
- source_id
- prompt_version
- summary_json
- created_at
```

### Data Lifecycle

```text
input topic
  -> temporary workflow state
  -> source retrieval
  -> chunk summaries
  -> final structured summaries
  -> Markdown output
```

## 5. Query Generation and Downflow

This is the "from user query to final summary" story.

### Step 1: User Query

The user provides a broad topic:

```python
run_research("Climate change adaptation in agriculture")
```

### Step 2: Planner Creates Sub-Tasks

The planner turns one big question into smaller tasks, for example:

- review datasets
- review methods
- review benchmarks
- review limitations

### Step 3: Web Search Generates Queries

For each sub-task:

1. The app asks the LLM for 2 search queries.
2. If that fails, the app builds 2 deterministic fallback queries from the topic and keywords.

Example:

```text
Topic: climate change adaptation in agriculture
Sub-task: benchmark crop-yield forecasting methods
Queries:
- climate change agriculture crop yield forecasting benchmark research paper
- climate change agriculture crop yield forecasting arxiv
```

### Step 4: Search Tools Run

The app searches:

- arXiv for academic papers
- Tavily for broader web sources

### Step 5: Filter, Rank, and Deduplicate

The app then:

- removes duplicates
- scores relevance
- drops obviously off-topic results
- keeps only the top results

### Step 6: Summarize Sources

The app:

1. downloads a PDF if available
2. extracts text
3. splits the text into chunks
4. summarizes each chunk
5. synthesizes one final paper summary

## 6. State Graphs and Workflows

### Main Workflow Graph

```text
START
  |
  v
planner
  |
  v
web_search
  |
  v
summarizer
```

### Beginner-Friendly State Definitions

- `idle`
  The app has not started yet.
- `planning`
  The app is turning the user topic into sub-tasks.
- `searching`
  The app is collecting candidate papers and web pages.
- `summarizing`
  The app is reading and summarizing the selected sources.
- `success`
  The report was generated and written to disk.
- `error`
  A step failed badly enough that the run could not continue.

### State Transition Example

```text
idle
  -> planning
  -> searching
  -> summarizing
  -> success
```

Possible error path:

```text
planning
  -> error
```

Possible degraded-but-still-works path:

```text
searching
  -> query LLM fails
  -> fallback queries used
  -> searching continues
```

## 7. Technologies Used

### Python Frameworks and Libraries

- Python
  Main programming language.
- LangGraph
  Runs the workflow as a state graph.
- LangChain Core
  Message objects and workflow helpers.
- Pydantic
  Validates structured data models.
- OpenAI Python client
  Sends requests to OpenRouter.
- arxiv
  Searches arXiv papers.
- Tavily
  Searches the web.
- pdfplumber
  Extracts text from PDFs.
- tiktoken
  Measures chunk sizes.
- tenacity
  Retries flaky network calls.
- pytest
  Testing.

### LLM Provider

- OpenRouter

### Authentication

The app uses API keys stored in environment variables.

### Logging

Python `logging` is used in places like the summarizer and LLM wrapper.

### Testing

Tests live in `tests/` and mock the LLM and search tools so they can run offline.

### Deployment Considerations

If you deploy this as a real service, consider:

- rate limits
- background jobs
- caching
- prompt versioning
- API-key management
- result persistence in a database
- request timeouts
- observability and logs

## 8. How to Run Locally

### Prerequisites

- Python 3.10 or newer
- A virtual environment
- An OpenRouter API key
- A Tavily API key for web search

### Setup

1. Create and activate a virtual environment.

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file.

Example:

```env
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_MODEL=stepfun/step-3.5-flash:free
OPENROUTER_FALLBACK_MODELS=
OPENROUTER_RETRY_ATTEMPTS=4
OPENROUTER_RETRY_BASE_DELAY=2
OPENROUTER_RETRY_MAX_DELAY=20
TAVILY_API_KEY=your_tavily_key
MAX_PAPERS_PER_QUERY=5
MAX_PAPERS_TOTAL=20
MAX_PDF_CHUNKS=4
LOG_LEVEL=INFO
```

4. Run the app.

```powershell
python main.py
```

### Example Command

If you want to call it from Python:

```python
from main import run_research

run_research("Applications of graph neural networks in healthcare")
```

## 9. Troubleshooting and Common Questions

### "I hit a rate limit"

Try:

- lowering `MAX_PAPERS_TOTAL`
- lowering `MAX_PDF_CHUNKS`
- adding `OPENROUTER_FALLBACK_MODELS`
- increasing retry settings

### "The search results are off-topic"

Try:

- making the original topic more specific
- adjusting planner prompts
- tightening the keyword scoring in `agents/web_search.py`

### "PDF extraction failed"

This can happen if:

- the PDF URL is invalid
- the PDF is scanned or image-only
- the site blocks downloads

Fallback behavior:

- the app uses abstract or page content if available

### "No papers were found"

Check:

- `TAVILY_API_KEY`
- network access
- whether your query is too narrow

### "Why does summarization take time?"

Because summarization is multi-step:

- download PDF
- extract text
- split into chunks
- summarize each chunk
- synthesize the final summary

### "Is there a frontend?"

Not yet.
Right now input is CLI-based through `main.py`.

### "Is there a database?"

Not yet.
Current storage is file-based plus in-memory workflow state.

## 10. Next Steps and Extensibility

This repo is a good base for experimentation.

Beginner-friendly extension ideas:

- Add a simple web UI with FastAPI or Streamlit
- Save runs to SQLite or PostgreSQL
- Add a job queue for long summarization tasks
- Store raw prompts and outputs for debugging
- Add caching so repeated searches are cheaper
- Add a reranker for better source selection
- Add prompt versioning
- Add support for other LLM providers
- Add user accounts and authentication
- Add a REST API for external clients

### Good Places to Extend

- `main.py`
  Change how the app starts and how input is provided.
- `graph.py`
  Add or reorder workflow steps.
- `agents/planner.py`
  Improve task decomposition.
- `agents/web_search.py`
  Improve query generation, filtering, or reranking.
- `agents/summarizer.py`
  Improve summarization strategy or output schema.
- `llm.py`
  Add new providers or routing logic.
- `state.py`
  Add new workflow fields and models.

## Quick Mental Model

If you are brand new, remember this:

```text
One user topic
  -> many sub-tasks
  -> many candidate sources
  -> a few selected papers
  -> many chunk summaries
  -> one final report
```

That is the core idea behind this app.
