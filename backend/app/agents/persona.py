from app.agents.base import render
from app.llm.prompts import PERSONA


def run(idea: str, discovery: str = "") -> str:
    return render(PERSONA, idea=idea, discovery=discovery)
