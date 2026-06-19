"""Node functions. Each wraps one agent and returns a partial state update.

Keeping nodes thin (just I/O wiring) makes the graph readable and the agents
independently testable.
"""
from __future__ import annotations
from app.graph.state import CopilotState
from app.agents import (
    discovery, persona, competitor, prd,
    prioritization, roadmap, gtm, pricing, critic,
)


def discovery_node(state: CopilotState) -> dict:
    out = discovery.run(state["idea"])
    return {"discovery": out, "artifacts": [{"type": "discovery", "content": out}]}


def persona_node(state: CopilotState) -> dict:
    out = persona.run(state["idea"], state.get("discovery", ""))
    return {"personas": out, "artifacts": [{"type": "personas", "content": out}]}


def competitor_node(state: CopilotState) -> dict:
    out = competitor.run(state["idea"])
    return {"competitors": out, "artifacts": [{"type": "competitors", "content": out}]}


def prd_node(state: CopilotState) -> dict:
    out = prd.run(state)
    return {"prd": out, "artifacts": [{"type": "prd", "content": out}]}


def prioritization_node(state: CopilotState) -> dict:
    out = prioritization.run(state)
    return {"prioritization": out, "artifacts": [{"type": "prioritization", "content": out}]}


def roadmap_node(state: CopilotState) -> dict:
    out = roadmap.run(state)
    return {"roadmap": out, "artifacts": [{"type": "roadmap", "content": out}]}


def gtm_node(state: CopilotState) -> dict:
    out = gtm.run(state)
    return {"gtm": out, "artifacts": [{"type": "gtm", "content": out}]}


def pricing_node(state: CopilotState) -> dict:
    out = pricing.run(state)
    return {"pricing": out, "artifacts": [{"type": "pricing", "content": out}]}


def critic_node(state: CopilotState) -> dict:
    score, notes = critic.run(state)
    return {"quality_score": score, "critic_notes": notes}
