"""Tavily web-search helper. Single wrapper so the search API lives in one place.

Returns [] if no key is set or the call fails, so callers degrade gracefully
instead of crashing. The competitor agent uses this to ground its analysis in
real companies rather than hallucinating them.
"""
from app.config import get_settings

settings = get_settings()

try:
    from tavily import TavilyClient
    _client = TavilyClient(api_key=settings.tavily_api_key) if settings.tavily_api_key else None
except Exception:  # package missing or bad key format
    _client = None


def search(query: str, max_results: int = 6) -> list[dict]:
    if _client is None:
        return []
    try:
        resp = _client.search(query=query, max_results=max_results)
        return resp.get("results", [])
    except Exception:
        # Network error, rate limit, bad key, etc. — fail soft.
        return []