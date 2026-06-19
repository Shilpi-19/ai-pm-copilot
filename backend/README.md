# Backend

FastAPI + LangGraph. See top-level README for setup and BUILD_PLAN.md for order.

Key idea: agents are tiny `run()` functions; the graph (graph/builder.py) wires
them; `services/run_service.py` is the single orchestration entrypoint the API
calls. All LLM calls funnel through `llm/client.py` so observability/retries are
added in one place.
