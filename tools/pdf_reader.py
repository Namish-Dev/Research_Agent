"""
tools/pdf_reader.py – Download and extract text from PDFs.

Accepts a file path or URL.  If it's a URL ending in .pdf, downloads it
first.  Uses pdfplumber for text extraction and tiktoken + langchain's
RecursiveCharacterTextSplitter for chunking.
"""

from __future__ import annotations

import os
import tempfile

import httpx
import pdfplumber
import tiktoken
from langchain_text_splitters import RecursiveCharacterTextSplitter


def _download_pdf(url: str) -> str:
    """Download a PDF from *url* into a temp file and return the path."""
    response = httpx.get(url, follow_redirects=True, timeout=60.0)
    response.raise_for_status()

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    tmp.write(response.content)
    tmp.close()
    return tmp.name


def _extract_text(pdf_path: str) -> tuple[str, str]:
    """Extract full text and the abstract (first-page text) from a PDF.

    Returns (full_text, abstract_text).
    """
    pages_text: list[str] = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            pages_text.append(text)

    full_text = "\n\n".join(pages_text)

    # Use the first page as a proxy for the abstract
    abstract_text = pages_text[0] if pages_text else ""

    return full_text, abstract_text


def _build_splitter() -> RecursiveCharacterTextSplitter:
    """Build a text splitter that counts tokens with tiktoken (gpt-4o)."""
    enc = tiktoken.encoding_for_model("gpt-4o")

    return RecursiveCharacterTextSplitter(
        chunk_size=3000,
        chunk_overlap=200,
        length_function=lambda t: len(enc.encode(t)),
        separators=["\n\n", "\n", ". ", " ", ""],
    )


def _is_pdf_url(source: str) -> bool:
    """Check if a source string looks like a URL pointing to a PDF."""
    if not source.startswith("http"):
        return False
    lower = source.rstrip("/").lower()
    # Explicit .pdf extension
    if lower.endswith(".pdf"):
        return True
    # arXiv PDF URLs: https://arxiv.org/pdf/XXXX.XXXXXvN
    if "arxiv.org/pdf/" in lower:
        return True
    # Any URL with 'pdf' in the path
    if "/pdf/" in lower or "/pdf?" in lower:
        return True
    return False


def read_pdf(source: str) -> list[str]:
    """Read a PDF from *source* (path or URL) and return text chunks.

    Chunk 0 always contains the full abstract regardless of size.
    """
    pdf_path = source
    temp_downloaded = False

    # Download if it looks like a PDF URL
    if _is_pdf_url(source):
        pdf_path = _download_pdf(source)
        temp_downloaded = True

    try:
        full_text, abstract_text = _extract_text(pdf_path)

        if not full_text.strip():
            return []

        splitter = _build_splitter()
        chunks = splitter.split_text(full_text)

        if not chunks:
            return [full_text]

        # Ensure chunk 0 contains the full abstract
        if abstract_text.strip():
            chunks[0] = abstract_text + "\n\n" + chunks[0]

        return chunks
    finally:
        # Clean up temp file
        if temp_downloaded and os.path.exists(pdf_path):
            os.unlink(pdf_path)
