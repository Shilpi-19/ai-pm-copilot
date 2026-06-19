"""Critic agent — LLM-as-judge. Scores the whole package against a rubric.

Two robustness lessons baked in here:
1. NO low max_tokens override. gemini-2.5-flash (and other "thinking" models)
   spend output tokens on internal reasoning before the visible answer, so a
   tight cap starves the actual JSON and truncates it. We use the generous
   default; you only pay for tokens actually produced, so the headroom is free.
2. Defensive parsing. LLM JSON is flaky — fenced, prefaced, or truncated. We
   try strict JSON, then salvage the score from a partial/truncated response,
   then fall back to a readable error. A truncated critique still yields a
   usable score instead of a meaningless 0.

Returns (overall_score: float, notes: str).
"""
import json
import re
from app.agents.base import render
from app.llm.prompts import CRITIC

_FIELDS = ("discovery", "personas", "competitors", "prd",
           "prioritization", "roadmap", "gtm", "pricing")


def _clip(text: str, limit: int = 2000) -> str:
    text = text or ""
    return text if len(text) <= limit else text[:limit] + "\n…[clipped]"


def _parse(raw: str) -> tuple[float, str]:
    cleaned = raw.strip()
    if cleaned.startswith("```"):                 # strip a ```json … ``` fence
        cleaned = cleaned.strip("`")
        if cleaned[:4].lower() == "json":
            cleaned = cleaned[4:]
        cleaned = cleaned.strip()

    # 1) strict parse (on the {...} slice, in case of stray prose around it)
    candidate = cleaned
    if "{" in candidate and "}" in candidate:
        candidate = candidate[candidate.find("{"): candidate.rfind("}") + 1]
    try:
        data = json.loads(candidate)
        score = float(data.get("overall_score", 0))
        notes = json.dumps(
            {k: data.get(k) for k in
             ("dimension_scores", "strengths", "weaknesses", "top_fix")},
            indent=2,
        )
        return score, notes
    except (json.JSONDecodeError, ValueError, TypeError):
        pass

    # 2) salvage: pull the score out even if the JSON tail was truncated
    m = re.search(r'"overall_score"\s*:\s*([0-9]+(?:\.[0-9]+)?)', raw)
    if m:
        return float(m.group(1)), (
            "Critic JSON was truncated; recovered the score only:\n" + raw[:800]
        )

    # 3) total failure
    return 0.0, "Critic returned unparseable output:\n" + raw[:800]


def run(state) -> tuple[float, str]:
    # No max_tokens override — use the default so "thinking" + JSON both fit.
    raw = render(CRITIC, **{f: _clip(state.get(f, "")) for f in _FIELDS})
    return _parse(raw)