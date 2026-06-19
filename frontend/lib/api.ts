// Thin client for the FastAPI backend. One place to change when routes evolve.
const BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";

export type Artifact = { type: string; content: string };
export type RunResponse = {
  project_id: string | null;
  quality_score: number | null;
  critic_notes: string | null;
  artifacts: Artifact[];
};

export async function createRun(idea: string): Promise<RunResponse> {
  const res = await fetch(`${BASE}/runs`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ idea }),
  });
  if (!res.ok) throw new Error(`Run failed: ${res.status}`);
  return res.json();
}
