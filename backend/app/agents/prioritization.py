"""Prioritization agent — RICE-scores the PRD's features. Reads: idea, prd."""
from app.agents.base import render
from app.llm.prompts import PRIORITIZATION


def run(state) -> str:
    return render(
        PRIORITIZATION,
        idea=state["idea"],
        prd=state.get("prd", ""),
    )