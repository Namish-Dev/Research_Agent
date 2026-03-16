"""
llm.py - Shared LLM factory for the research agent.

All chat requests are routed through OpenRouter via the official OpenAI client.
This avoids a broken langchain-openai/langchain-core version mismatch in the venv.
"""

from __future__ import annotations

from dataclasses import dataclass
import logging
import time
from types import SimpleNamespace
from typing import Any

from openai import APIError, APITimeoutError, OpenAI, RateLimitError

import config

logger = logging.getLogger(__name__)


@dataclass
class OpenRouterChatModel:
    """Small adapter that exposes a LangChain-like .invoke() interface."""

    model: str
    api_key: str
    base_url: str
    temperature: float
    default_headers: dict[str, str]
    max_retries: int = 2
    fallback_models: list[str] | None = None
    retry_attempts: int = 4
    retry_base_delay: float = 2.0
    retry_max_delay: float = 20.0

    def __post_init__(self) -> None:
        self._client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            default_headers=self.default_headers,
            max_retries=self.max_retries,
        )

    def _normalize_content(self, content: Any) -> str:
        """Flatten message content into plain text for the OpenAI chat API."""
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            parts: list[str] = []
            for item in content:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, dict) and item.get("type") == "text":
                    parts.append(str(item.get("text", "")))
                else:
                    parts.append(str(item))
            return "\n".join(part for part in parts if part)
        return str(content)

    def _convert_message(self, message: Any) -> dict[str, str]:
        """Convert LangChain message objects into OpenAI chat messages."""
        role_map = {
            "human": "user",
            "ai": "assistant",
            "system": "system",
            "tool": "tool",
        }
        role = role_map.get(getattr(message, "type", ""), "user")
        return {
            "role": role,
            "content": self._normalize_content(getattr(message, "content", message)),
        }

    def _candidate_models(self) -> list[str]:
        """Return the primary model followed by any configured fallbacks."""
        candidates = [self.model]
        for model in self.fallback_models or []:
            if model and model not in candidates:
                candidates.append(model)
        return candidates

    def invoke(self, messages: Any) -> SimpleNamespace:
        """Run a chat completion and return an object with .content."""
        if isinstance(messages, str):
            payload = [{"role": "user", "content": messages}]
        else:
            payload = [self._convert_message(message) for message in messages]

        last_error: Exception | None = None
        for model_name in self._candidate_models():
            for attempt in range(1, self.retry_attempts + 1):
                try:
                    response = self._client.chat.completions.create(
                        model=model_name,
                        messages=payload,
                        temperature=self.temperature,
                    )
                    content = response.choices[0].message.content or ""
                    return SimpleNamespace(content=content)
                except (RateLimitError, APITimeoutError, APIError) as exc:
                    last_error = exc
                    if attempt >= self.retry_attempts:
                        logger.warning(
                            "LLM call failed on model %s after %d attempts: %s",
                            model_name,
                            attempt,
                            exc,
                        )
                        break

                    wait_time = min(self.retry_base_delay * (2 ** (attempt - 1)), self.retry_max_delay)
                    logger.warning(
                        "LLM call failed on model %s (attempt %d/%d). Waiting %.1fs before retrying.",
                        model_name,
                        attempt,
                        self.retry_attempts,
                        wait_time,
                    )
                    time.sleep(wait_time)

        if last_error is not None:
            raise last_error
        raise RuntimeError("LLM invocation failed before a request was made.")


def build_llm(*, temperature: float) -> OpenRouterChatModel:
    """Create a chat model backed by OpenRouter."""

    if not config.OPENROUTER_API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY is not set. Add it to your environment or .env before running the agent."
        )

    kwargs = {
        "model": config.OPENROUTER_MODEL,
        "api_key": config.OPENROUTER_API_KEY,
        "base_url": config.OPENROUTER_BASE_URL,
        "temperature": temperature,
        "max_retries": 2,
        "fallback_models": config.OPENROUTER_FALLBACK_MODELS,
        "retry_attempts": config.OPENROUTER_RETRY_ATTEMPTS,
        "retry_base_delay": config.OPENROUTER_RETRY_BASE_DELAY,
        "retry_max_delay": config.OPENROUTER_RETRY_MAX_DELAY,
    }

    headers = {}
    if config.OPENROUTER_HTTP_REFERER:
        headers["HTTP-Referer"] = config.OPENROUTER_HTTP_REFERER
    if config.OPENROUTER_APP_NAME:
        headers["X-Title"] = config.OPENROUTER_APP_NAME

    return OpenRouterChatModel(default_headers=headers, **kwargs)
