# Build Plan — block by block

Each block is independently runnable and testable. Don't start a block until the
previous one runs. This ordering front-loads the riskiest unknown (does the
graph orchestrate real LLM calls at all?) and defers polish.

---

## Block 0 — Prove the skeleton runs (½ day)
- Install deps, set ANTHROPIC_API_KEY, confirm the current model string in docs.
- `POST /runs` with a real idea. Discovery + persona should return real output;
  everything else returns labelled stubs.
- **Done when:** /docs works and you get a 200 with artifacts array.

## Block 1 — Make all 9 agents real (2–3 days)  ← biggest chunk
- For each stub agent (competitor, prd, prioritization, roadmap, gtm, pricing,
  critic): write a prompt pair in `llm/prompts`, implement `run(...)`.
- Do them one at a time; after each, re-run /runs and read the output critically.
- Competitor agent: integrate Tavily (real search) to avoid hallucinated rivals.
- **Done when:** every artifact is genuine model output, not a stub string.

## Block 2 — Persistence (1–2 days)
- Stand up Postgres (docker compose), apply `db/schema.sql`.
- In `run_service`, after the graph finishes, write the run + artifacts to DB.
- Wire `/projects` routes to the DB; build the dashboard + project pages.
- **Done when:** a run survives a server restart and shows on the dashboard.

## Block 3 — Structured outputs (1–2 days)
- Move from free-text to structured artifacts (e.g. personas as JSON, RICE
  scores as a table). Use Anthropic tool calling for schema enforcement.
- Render structured data in typed React components, not <pre> dumps.
- **Done when:** the frontend renders real tables/cards, not raw text.

## Block 4 — Streaming + progress UX (1–2 days)
- Switch `graph.invoke` → `graph.stream`; push node-by-node progress to the UI
  (SSE or polling). Show "Discovery ✓ … PRD running…".
- **Done when:** the user sees agents complete live instead of one long wait.

## Block 5 — Graph sophistication (2 days)
- Parallelize discovery + competitor.
- Add a conditional edge: if critic score < 7, loop back to the weak agent once.
- **Done when:** low-quality runs visibly self-correct.

## Block 6 — Evaluation layer (2 days)
- Define a rubric; make the critic score each artifact against it.
- Add a small offline eval set (5–10 ideas) + LangSmith tracing.
- **Done when:** you can show before/after quality numbers from prompt changes.

## Block 7 — Auth + deploy (1–2 days)
- Clerk or Supabase auth; scope projects to users.
- Deploy backend (Railway) + frontend (Vercel).
- **Done when:** a stranger can sign in and run it.

---

## Interview-value notes
- The **critic + retry loop** (Block 5) and **eval layer** (Block 6) are what
  separate this from a prompt-chaining toy. Lead with those in interviews.
- Be ready to explain *why LangGraph over a plain chain*: shared state,
  conditional routing, and streaming/checkpointing — not just "it's a framework."
- Have an honest answer for failure modes: hallucinated competitors, vague
  ideas producing generic PRDs, cost per run. Knowing the weaknesses reads as
  senior; pretending there are none reads as junior.
