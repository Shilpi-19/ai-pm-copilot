"""Roadmap agent — phases the prioritized features. Reads: idea, prioritization."""
from app.agents.base import render
from app.llm.prompts import ROADMAP


def run(state) -> str:
    return render(
        ROADMAP,
        idea=state["idea"],
        prioritization=state.get("prioritization", ""),
    )