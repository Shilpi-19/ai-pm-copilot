from app.agents.base import render
# from backend.app.llm.prompts import DISCOVERY
from app.llm.prompts import DISCOVERY


def run(idea: str) -> str:
    """Turn a raw idea into vision + problem statement.
    Failure modes to handle later: empty idea, idea too vague, LLM refusal.
    """
    return render(DISCOVERY, idea=idea)
