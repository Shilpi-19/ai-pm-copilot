"""Shared LangGraph state. Every node reads from and writes to this dict.

LangGraph merges returned partial dicts into the state. For fields that several
nodes append to, use an Annotated reducer (see `artifacts`).
"""
from __future__ import annotations
from typing import Annotated, TypedDict
import operator


class CopilotState(TypedDict, total=False):
    # input
    idea: str
    project_id: str | None

    # intermediate artifacts (each agent fills its slot)
    discovery: str
    personas: str
    competitors: str
    prd: str
    prioritization: str
    roadmap: str
    gtm: str
    pricing: str

    # critic
    quality_score: float
    critic_notes: str

    # accumulates across nodes via the operator.add reducer
    artifacts: Annotated[list[dict], operator.add]
