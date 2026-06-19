# """Thin wrapper around the Anthropic SDK.

# NOTE: The SDK surface (anthropic.Anthropic().messages.create) is stable, but
# model identifiers and parameters change. Confirm against:
#   https://docs.claude.com/en/api/overview
# This wrapper deliberately reads the model from settings rather than hardcoding.
# """
# from __future__ import annotations
# import anthropic
# from app.config import get_settings

# settings = get_settings()
# _client = anthropic.Anthropic(api_key=settings.anthropic_api_key)


# def complete(system: str, user: str, max_tokens: int = 4096, temperature: float = 0.4) -> str:
#     """Single-shot text completion. Returns concatenated text blocks.

#     TODO(block 3): add structured-output variant using tool calling, retries,
#     and token/cost logging. Keep this function the single choke point for all
#     LLM calls so observability is easy to bolt on.
#     """
#     resp = _client.messages.create(
#         model=settings.anthropic_model,
#         max_tokens=max_tokens,
#         temperature=temperature,
#         system=system,
#         messages=[{"role": "user", "content": user}],
#     )
#     return "".join(block.text for block in resp.content if getattr(block, "type", None) == "text")


"""LLM client — OpenAI-compatible, so it works with ANY provider that exposes an
OpenAI-style endpoint: Google Gemini, Groq, OpenRouter, etc. Switch providers by
changing three env vars (LLM_API_KEY, LLM_BASE_URL, LLM_MODEL) — no code change.

complete() retries transient failures (503 high-demand, 429 rate limits, timeouts,
connection blips) with exponential backoff, so a single hiccup doesn't kill an
entire multi-agent run. Non-retryable errors (bad key, bad model name) raise
immediately so you see the real problem instead of waiting through pointless retries.
"""
import time
from openai import (
    OpenAI,
    RateLimitError,        # 429 — rate / quota
    InternalServerError,   # 5xx — includes 503 "high demand"
    APITimeoutError,
    APIConnectionError,
)
from app.config import get_settings

settings = get_settings()
print(f"[LLM] using model={settings.llm_model!r}  base_url={settings.llm_base_url!r}")
_client = OpenAI(api_key=settings.llm_api_key, base_url=settings.llm_base_url)

_RETRYABLE = (RateLimitError, InternalServerError, APITimeoutError, APIConnectionError)
_MAX_ATTEMPTS = 5


def complete(system: str, user: str, max_tokens: int = 8000, temperature: float = 0.4) -> str:
    last_err = None
    for attempt in range(_MAX_ATTEMPTS):
        try:
            resp = _client.chat.completions.create(
                model=settings.llm_model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
            )
            return resp.choices[0].message.content or ""
        except _RETRYABLE as err:
            last_err = err
            if attempt == _MAX_ATTEMPTS - 1:
                raise
            wait = 2 ** attempt  # 1, 2, 4, 8 seconds
            print(f"[LLM] transient error ({type(err).__name__}); retrying in {wait}s "
                  f"(attempt {attempt + 1}/{_MAX_ATTEMPTS})")
            time.sleep(wait)
    raise last_err  # pragma: no cover