"""Builds and compiles the LangGraph StateGraph.

IMPORTANT: LangGraph's API has changed across minor versions. The imports and
methods below match the 0.2.x line. If you pin a different version, check:
  https://langchain-ai.github.io/langgraph/

Flow (v0 — sequential, simple to reason about):

    START
      |
   discovery
      |
   competitor          <-- these two could later run in parallel
      |
   persona
      |
     prd
      |
  prioritization
      |
   roadmap
      |
     gtm
      |
   pricing
      |
   critic
      |
     END

Block 5 upgrade: split discovery/competitor into parallel branches and add a
conditional edge after `critic` that loops back to `prd` if quality_score < 7.
"""
from __future__ import annotations
from langgraph.graph import StateGraph, START, END

from app.graph.state import CopilotState
from app.graph import nodes


def build_graph():
    g = StateGraph(CopilotState)

    # Node names MUST NOT equal any state key, or LangGraph raises
    # "'<name>' is already being used as a state key". Hence the _step suffix.
    g.add_node("discovery_step", nodes.discovery_node)
    g.add_node("competitor_step", nodes.competitor_node)
    g.add_node("persona_step", nodes.persona_node)
    g.add_node("prd_step", nodes.prd_node)
    g.add_node("prioritization_step", nodes.prioritization_node)
    g.add_node("roadmap_step", nodes.roadmap_node)
    g.add_node("gtm_step", nodes.gtm_node)
    g.add_node("pricing_step", nodes.pricing_node)
    g.add_node("critic_step", nodes.critic_node)

    g.add_edge(START, "discovery_step")
    g.add_edge("discovery_step", "competitor_step")
    g.add_edge("competitor_step", "persona_step")
    g.add_edge("persona_step", "prd_step")
    g.add_edge("prd_step", "prioritization_step")
    g.add_edge("prioritization_step", "roadmap_step")
    g.add_edge("roadmap_step", "gtm_step")
    g.add_edge("gtm_step", "pricing_step")
    g.add_edge("pricing_step", "critic_step")
    g.add_edge("critic_step", END)

    return g.compile()


# Compile once at import; cheap and reused per request.
graph = build_graph()