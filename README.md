# AI PM Copilot — Scaffold

A multi-agent system that turns a product idea into a strategy package
(vision, personas, PRD, competitors, prioritization, roadmap, GTM, pricing),
graded by a critic agent.

**Stack:** FastAPI + LangGraph (backend) · Next.js (frontend) · PostgreSQL · Anthropic API · Tavily.

> ⚠️ This is a **scaffold to build on, not a finished app.** Most agents are
> stubs. It has not been run end-to-end with real API/DB connections — that's
> your first job (Block 0 below). Dependency versions and the LangGraph/Anthropic
> APIs should be confirmed against current docs; treat the pins as starting points.

## Run it locally (Block 0 — prove the skeleton works)

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add your ANTHROPIC_API_KEY, confirm ANTHROPIC_MODEL
uvicorn app.main:app --reload
# visit http://localhost:8000/docs  → POST /runs with {"idea": "Build an AI SEO platform"}
```
At this point discovery + persona return real LLM output; the rest return
labelled stubs. That's expected — you'll replace stubs block by block.

### Database (when you reach Block 2)
```bash
docker compose up -d db
psql postgresql://postgres:postgres@localhost:5432/aipm -f db/schema.sql
```

### Frontend
```bash
cd frontend
npm install next@latest react@latest react-dom@latest
cp .env.example .env.local
npm run dev                 # http://localhost:3000
```

## Repo layout
```
backend/app
  main.py            FastAPI app + CORS
  config.py          env-driven settings
  api/routes/        health, runs, projects
  agents/            one module per agent (discovery & persona real; rest stubs)
  graph/             LangGraph: state.py, nodes.py, builder.py
  llm/               client.py (Anthropic wrapper) + prompts/
  schemas/           Pydantic request/response models
  db/                SQLAlchemy engine + ORM models
  services/          run_service.py (orchestration entrypoint)
frontend
  app/               App Router pages (page=idea input, dashboard, project)
  components/        ArtifactCard, IdeaInput
  lib/api.ts         backend client
db/schema.sql        starter Postgres schema
docker-compose.yml   local Postgres
```

## See BUILD_PLAN.md for the block-by-block sequence.
