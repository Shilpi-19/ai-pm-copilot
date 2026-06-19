"""GTM agent. Reads: idea, discovery, personas, competitors (may be a stub)."""
from app.agents.base import render
from app.llm.prompts import GTM


def run(state) -> str:
    return render(
        GTM,
        idea=state["idea"],
        discovery=state.get("discovery", ""),
        personas=state.get("personas", ""),
        competitors=state.get("competitors", ""),
    )