"""Pricing agent. Reads: idea, personas, competitors (may be a stub), prd."""
from app.agents.base import render
from app.llm.prompts import PRICING


def run(state) -> str:
    return render(
        PRICING,
        idea=state["idea"],
        personas=state.get("personas", ""),
        competitors=state.get("competitors", ""),
        prd=state.get("prd", ""),
    )