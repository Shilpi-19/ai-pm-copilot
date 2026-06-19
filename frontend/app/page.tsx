"use client";
import { useEffect, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { createRun, type RunResponse } from "@/lib/api";
import { getHistory, saveRun, deleteRun, clearHistory, type HistoryEntry } from "@/lib/history";

const PIPELINE = [
  { type: "discovery",      n: "01", title: "Discovery",      role: "Vision & problem" },
  { type: "personas",       n: "02", title: "Personas",       role: "Who it's for" },
  { type: "competitors",    n: "03", title: "Competitors",    role: "The landscape" },
  { type: "prd",            n: "04", title: "PRD",            role: "Requirements" },
  { type: "prioritization", n: "05", title: "Prioritization", role: "RICE scoring" },
  { type: "roadmap",        n: "06", title: "Roadmap",        role: "Phased plan" },
  { type: "gtm",            n: "07", title: "Go-to-market",   role: "Launch strategy" },
  { type: "pricing",        n: "08", title: "Pricing",        role: "Model & tiers" },
];

type View = "idea" | "package" | "critic";
type Status = "idle" | "running" | "done" | "error";
type CriticNotes = {
  dimension_scores?: Record<string, number>;
  strengths?: string[]; weaknesses?: string[]; top_fix?: string;
};

function ago(ts: number): string {
  const s = Math.floor((Date.now() - ts) / 1000);
  if (s < 60) return "just now";
  const m = Math.floor(s / 60); if (m < 60) return `${m}m ago`;
  const h = Math.floor(m / 60); if (h < 24) return `${h}h ago`;
  return `${Math.floor(h / 24)}d ago`;
}

export default function Home() {
  const [idea, setIdea] = useState("");
  const [status, setStatus] = useState<Status>("idle");
  const [view, setView] = useState<View>("idea");
  const [result, setResult] = useState<RunResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [activeSec, setActiveSec] = useState("discovery");
  const [history, setHistory] = useState<HistoryEntry[]>([]);

  useEffect(() => { setHistory(getHistory()); }, []);

  async function onRun() {
    setStatus("running"); setError(null); setResult(null);
    try {
      const r = await createRun(idea);
      setResult(r); setStatus("done"); setView("package");
      saveRun(idea, r); setHistory(getHistory());
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong."); setStatus("error");
    }
  }

  function openHistory(h: HistoryEntry) {
    setResult(h.result); setIdea(h.idea); setStatus("done"); setView("package");
    setActiveSec("discovery");
  }
  function onDelete(id: string) { setHistory(deleteRun(id)); }
  function onClearAll() { clearHistory(); setHistory([]); }
  function newIdea() { setView("idea"); setStatus("idle"); setResult(null); }

  const byType = (t: string) => result?.artifacts.find((a) => a.type === t)?.content ?? "";
  const hasResult = status === "done" && !!result;

  let critic: CriticNotes | null = null;
  if (result?.critic_notes) { try { critic = JSON.parse(result.critic_notes); } catch { critic = null; } }

  function goToSection(t: string) {
    setActiveSec(t);
    document.getElementById(`sec-${t}`)?.scrollIntoView({ behavior: "smooth" });
  }
  function exportPdf() {
    const prev = document.title;
    document.title = idea.slice(0, 50) || "AI PM Strategy";
    window.print();
    setTimeout(() => { document.title = prev; }, 500);
  }

  const statusLabel = status === "running" ? "Working" : status === "error" ? "Error" : "System Ready";

  return (
    <div className="app">
      <nav className="nav">
        <div className="nav-in">
          <div className="brand"><span className="logo">▣</span> AI PM Copilot</div>
          <div className="tabs">
            <button className={`tab ${view === "idea" ? "active" : ""}`} onClick={() => setView("idea")}>Idea</button>
            <button className={`tab ${view === "package" ? "active" : ""}`} onClick={() => setView("package")} disabled={!hasResult}>Package</button>
            <button className={`tab ${view === "critic" ? "active" : ""}`} onClick={() => setView("critic")} disabled={!hasResult}>Critic</button>
          </div>
          <div className={`status ${status === "running" ? "busy" : ""}`}><span className="led" /> {statusLabel}</div>
        </div>
      </nav>

      <div className="wrap">
        {/* IDEA */}
        {view === "idea" && (
          <div className="idea-view">
            <section className="hero">
              <h1>An idea in.<span className="accent">A strategy package out.</span></h1>
              <p>Deploy a line of specialist agents to turn a product idea into a vision, personas,
                competitive read, full PRD, prioritization, roadmap, go-to-market and pricing — graded by a critic.</p>
            </section>

            <div className="idea-grid">
              <div className="card context">
                <div className="context-top">
                  <span className="card-label">Project context</span>
                  <span className="charcount">{idea.length} / 2000</span>
                </div>
                <textarea value={idea} maxLength={2000} disabled={status === "running"}
                  onChange={(e) => setIdea(e.target.value)}
                  placeholder="Describe your product idea, target audience, and key challenges…" />
                <div className="context-foot">
                  <button className="btn btn-primary" onClick={onRun}
                    disabled={status === "running" || idea.trim().length < 3}>
                    {status === "running" ? "Working…" : "Generate strategy  ✦"}
                  </button>
                </div>
              </div>

              <div className="card agents">
                <span className="card-label">Agent orchestration</span>
                {PIPELINE.map((p) => (
                  <div className={`agent ${status === "running" ? "busy" : ""}`} key={p.type}>
                    <span className="an">{p.n}</span>
                    <div><div className="name">{p.title}</div><div className="role">{p.role}</div></div>
                    <span className="st">{status === "running" ? "WORKING" : hasResult ? "DONE" : "READY"}</span>
                  </div>
                ))}
              </div>
            </div>

            {history.length > 0 && (
              <div className="card history">
                <div className="history-top">
                  <span className="card-label">Recent runs</span>
                  <button className="hist-clear" onClick={onClearAll}>Clear all</button>
                </div>
                {history.map((h) => (
                  <div className="hist-item" key={h.id}>
                    <button className="hist-open" onClick={() => openHistory(h)}>
                      <span className="hist-idea">{h.idea.slice(0, 80)}</span>
                      <span className="hist-meta">{h.result.quality_score ?? "—"}/10 · {ago(h.createdAt)}</span>
                    </button>
                    <button className="hist-del" onClick={() => onDelete(h.id)} aria-label="Delete run">×</button>
                  </div>
                ))}
              </div>
            )}

            {error && <p className="error">{error}</p>}
            <p className="note">~9 agent calls per run · re-open past runs free from history</p>
          </div>
        )}

        {/* PACKAGE */}
        {view === "package" && hasResult && (
          <div className="pkg">
            <header className="pkg-head">
              <p className="eyebrow">AI-generated strategy</p>
              <h1>{idea.slice(0, 80) || "Strategy package"}</h1>
              <p>A complete product strategy package — vision through pricing — generated and self-graded.</p>
              <div className="pkg-actions">
                <button className="btn btn-primary" onClick={exportPdf}>⬇ Export PDF</button>
                <button className="btn btn-ghost" onClick={() => setView("critic")}>View critic score</button>
                <button className="btn btn-ghost" onClick={newIdea}>+ New idea</button>
              </div>
            </header>

            <div className="pkg-grid">
              <aside className="sidebar">
                <div className="card summary">
                  <h3>Quick summary</h3>
                  <div className="summary-row"><span className="k">Quality</span>
                    <span className="v"><span className="pill amber">{result!.quality_score ?? "—"} / 10</span></span></div>
                  <div className="summary-row"><span className="k">Artifacts</span><span className="v">{result!.artifacts.length}</span></div>
                  <div className="summary-row"><span className="k">Author</span><span className="v">AI Copilot</span></div>
                </div>
                <nav className="card secnav">
                  <span className="card-label">Sections</span>
                  {PIPELINE.filter((p) => byType(p.type)).map((p) => (
                    <button key={p.type} className={activeSec === p.type ? "active" : ""} onClick={() => goToSection(p.type)}>
                      <span className="sn">{p.n}</span> {p.title}
                    </button>
                  ))}
                </nav>
              </aside>

              <main>
                {PIPELINE.map((p) => {
                  const content = byType(p.type);
                  if (!content) return null;
                  return (
                    <article className="card section" id={`sec-${p.type}`} key={p.type}>
                      <header className="section-head"><span className="num">{p.n}</span><h2>{p.title}</h2></header>
                      <div className="doc"><ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown></div>
                    </article>
                  );
                })}
              </main>
            </div>
          </div>
        )}

        {/* CRITIC */}
        {view === "critic" && hasResult && (
          <div className="critic-view">
            <div className="critic">
              <p className="eyebrow">Self-assessment</p>
              <div className="card score-hero">
                <div className="big">{result!.quality_score ?? "—"}<small> / 10</small></div>
                <div style={{ flex: 1 }}>
                  {critic?.dimension_scores ? (
                    <div className="dims">
                      {Object.entries(critic.dimension_scores).map(([k, v]) => (
                        <div className="dim" key={k}>
                          <span style={{ textTransform: "capitalize" }}>{k}</span>
                          <span className="track"><span className="fill" style={{ width: `${(Number(v) / 10) * 100}%` }} /></span>
                          <span>{v}</span>
                        </div>
                      ))}
                    </div>
                  ) : <p className="note">{result!.critic_notes}</p>}
                </div>
              </div>
              {(critic?.strengths || critic?.weaknesses) && (
                <div className="cols">
                  <div className="card section"><header className="section-head"><h2>Strengths</h2></header>
                    <ul>{critic?.strengths?.map((s, i) => <li key={i}>{s}</li>)}</ul></div>
                  <div className="card section"><header className="section-head"><h2>Weaknesses</h2></header>
                    <ul>{critic?.weaknesses?.map((s, i) => <li key={i}>{s}</li>)}</ul></div>
                </div>
              )}
              {critic?.top_fix && <div className="fix"><strong>Top fix:</strong> {critic.top_fix}</div>}
            </div>
          </div>
        )}
      </div>

      <footer>AI PM Copilot · LangGraph + FastAPI · Gemini</footer>
    </div>
  );
}