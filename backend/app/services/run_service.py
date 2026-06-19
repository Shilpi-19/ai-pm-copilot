"""Orchestration entrypoint the API calls. Keeps graph details out of routes."""
from app.graph.builder import graph
from app.graph.state import CopilotState


def run_copilot(idea: str, project_id: str | None = None) -> dict:
    initial: CopilotState = {"idea": idea, "project_id": project_id, "artifacts": []}
    final_state = graph.invoke(initial)
    return {
        "project_id": project_id,
        "quality_score": final_state.get("quality_score"),
        "critic_notes": final_state.get("critic_notes"),
        "artifacts": final_state.get("artifacts", []),
    }

# TODO(block 7): stream node-by-node progress to the frontend using
# graph.stream(...) instead of invoke(...), and persist each artifact to the DB.
