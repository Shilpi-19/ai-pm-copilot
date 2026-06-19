"""Competitor agent — grounded in real web search via Tavily.

Pattern differs from the text-only agents: it fetches evidence first, then asks
the LLM to synthesize. This is the anti-hallucination move worth explaining in
interviews — the model analyzes retrieved facts instead of recalling rivals.
"""
from app.agents.base import render
from app.llm.prompts import COMPETITOR
from app.services.search import search


def run(idea: str) -> str:
    results = search(f"{idea} competitors alternatives", max_results=6)
    if results:
        snippets = "\n\n".join(
            f"- {r.get('title', '')}\n  {r.get('url', '')}\n  {r.get('content', '')[:500]}"
            for r in results
        )
        source = "live Tavily web search"
    else:
        snippets = "(no search results — Tavily key missing or the search failed)"
        source = "NO live data available; rely on prior knowledge and mark all rows unverified"
    return render(COMPETITOR, idea=idea, snippets=snippets, source=source, max_tokens=3000)