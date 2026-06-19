"""Shared helper so every agent calls the LLM the same way.

Each agent module exposes a `run(...)` function. They stay deliberately tiny:
pull a prompt template, format it, call the LLM. All the cleverness (structured
output, tools, retries) belongs in llm/client.py so it's centralized.
"""
from app.llm.client import complete

# Global concision directive appended to every system prompt. This is the real
# lever for shorter-but-complete output: it keeps actual generated tokens (and
# therefore cost) down while preserving structure and specifics. It says nothing
# about output FORMAT, so it won't conflict with agents that require a specific
# shape (e.g. the critic's JSON-only requirement).
_STYLE = (
    " Be complete but concise: include every required section and all concrete "
    "specifics (numbers, names, IDs), while cutting filler, preamble, hedging, "
    "and repetition. Budget your length so the answer is finished and never cut "
    "off mid-thought; if space gets tight, tighten wording rather than dropping "
    "required content."
)


def render(template_pair: tuple[str, str], *, max_tokens: int = 8000, **kwargs) -> str:
    # max_tokens is a CEILING (a safety net against truncation), not a target and
    # not a cost driver — you pay for tokens actually generated. We keep it high
    # so nothing truncates, and rely on _STYLE above to keep real output compact.
    system, user_tmpl = template_pair
    return complete(
        system=system + _STYLE,
        user=user_tmpl.format(**kwargs),
        max_tokens=max_tokens,
    )