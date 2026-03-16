"""
config.py – Load environment variables from .env and expose them
as typed module-level constants for the rest of the application.
"""

import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL: str = os.getenv("OPENROUTER_MODEL", "stepfun/step-3.5-flash:free")
OPENROUTER_BASE_URL: str = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
OPENROUTER_APP_NAME: str = os.getenv("OPENROUTER_APP_NAME", "research-agent")
OPENROUTER_HTTP_REFERER: str = os.getenv("OPENROUTER_HTTP_REFERER", "http://localhost")
OPENROUTER_FALLBACK_MODELS: list[str] = [
    model.strip()
    for model in os.getenv("OPENROUTER_FALLBACK_MODELS", "").split(",")
    if model.strip()
]
OPENROUTER_RETRY_ATTEMPTS: int = int(os.getenv("OPENROUTER_RETRY_ATTEMPTS", "4"))
OPENROUTER_RETRY_BASE_DELAY: float = float(os.getenv("OPENROUTER_RETRY_BASE_DELAY", "2"))
OPENROUTER_RETRY_MAX_DELAY: float = float(os.getenv("OPENROUTER_RETRY_MAX_DELAY", "20"))


# GEMINI_API_KEY: str = os.getenv("Gemini_API_KEY", "")
# GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# ── Tavily (web search) ────────────────────────────────────────────────────────
TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")

# ── Vector store (ChromaDB) ───────────────────────────────────────────────────
# CHROMA_PERSIST_DIR: str = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
# CHROMA_COLLECTION_NAME: str = os.getenv("CHROMA_COLLECTION_NAME", "research_papers")

# ── Agent behaviour ───────────────────────────────────────────────────────────
MAX_REVISION_ROUNDS: int = int(os.getenv("MAX_REVISION_ROUNDS", "3"))
MAX_PAPERS_PER_QUERY: int = int(os.getenv("MAX_PAPERS_PER_QUERY", "5"))
MAX_PAPERS_TOTAL: int = int(os.getenv("MAX_PAPERS_TOTAL", "20"))
MAX_PDF_CHUNKS: int = int(os.getenv("MAX_PDF_CHUNKS", "4"))

# ── Logging / debugging ───────────────────────────────────────────────────────
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
LANGCHAIN_TRACING_V2: str = os.getenv("LANGCHAIN_TRACING_V2", "false")
LANGCHAIN_API_KEY: str = os.getenv("LANGCHAIN_API_KEY", "")
LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "research-agent")
