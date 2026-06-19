import type { RunResponse } from "./api";

export type HistoryEntry = {
  id: string;
  idea: string;
  createdAt: number;
  result: RunResponse;
};

const KEY = "aipm:history";
const MAX = 25;

export function getHistory(): HistoryEntry[] {
  if (typeof window === "undefined") return [];
  try {
    return JSON.parse(localStorage.getItem(KEY) || "[]");
  } catch {
    return [];
  }
}

export function saveRun(idea: string, result: RunResponse): HistoryEntry {
  const entry: HistoryEntry = {
    id: (globalThis.crypto?.randomUUID?.() ?? String(Date.now())),
    idea,
    createdAt: Date.now(),
    result,
  };
  const next = [entry, ...getHistory()].slice(0, MAX);
  try { localStorage.setItem(KEY, JSON.stringify(next)); } catch { /* quota/full */ }
  return entry;
}

export function deleteRun(id: string): HistoryEntry[] {
  const next = getHistory().filter((h) => h.id !== id);
  try { localStorage.setItem(KEY, JSON.stringify(next)); } catch {}
  return next;
}

export function clearHistory(): void {
  try { localStorage.removeItem(KEY); } catch {}
}