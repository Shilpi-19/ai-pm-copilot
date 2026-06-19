"""PRD agent — turns idea + discovery + personas into a real PRD.

This is the worked-example template for all the text-only agents. The pattern:
  1. read the upstream artifacts you need out of `state`
  2. call render(PROMPT, **those fields)
The node (graph/nodes.py) already passes the full state in, so an agent can use
as much or as little upstream context as it needs.

Failure modes to watch: if discovery/personas are empty (an upstream agent
failed), the PRD will be generic. Block 6's critic should catch that.
"""
from app.agents.base import render
from app.llm.prompts import PRD


def run(state) -> str:
    return render(
        PRD,
        idea=state["idea"],
        discovery=state.get("discovery", ""),
        personas=state.get("personas", ""),
    )
