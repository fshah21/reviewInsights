// The contract between this frontend and your FastAPI backend.
const API_URL = import.meta.env.VITE_API_URL ?? "";
export const THEMES = ["food", "service", "ambience", "price", "hygiene", "location", "other"] as const;
export const SENTIMENTS = ["negative", "positive", "neutral"] as const;

export type Tag = {
  theme: (typeof THEMES)[number];
  sentiment: (typeof SENTIMENTS)[number];
  evidence: string;
};

export type Review = {
  review_id: string;
  rating: number;
  date: string;
  text: string;
  tags: Tag[];
};

export type Upload = {
  status: "processing" | "done" | "failed";
  total: number;
  done: number;
  error: string | null;
};

export type ReviewPage = { total: number; items: Review[] };

export type ThemeCount = { theme: Tag["theme"]; negative: number; positive: number };

export type Action = { theme: Tag["theme"]; action: string; complaints: number; quotes: string[] };

export function getActions(id: string) {
  return request<{ actions: Action[] }>(`/api/uploads/${encodeURIComponent(id)}/actions`);
}

export function getSummary(id: string) {
  return request<{ themes: ThemeCount[] }>(`/api/uploads/${encodeURIComponent(id)}/summary`);
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(API_URL + path, options).catch(() => {
    throw new Error("Can't reach the server. Is it running?");
  });
  const body = await res.json().catch(() => null);
  if (!res.ok || body === null) {
    // FastAPI's HTTPException(400, "message") arrives here as { detail: "message" }
    const detail = body?.detail;
    throw new Error(typeof detail === "string" ? detail : `The server returned an error (${res.status}).`);
  }
  return body as T;
}

export function uploadCsv(file: File) {
  const form = new FormData();
  form.append("file", file);
  return request<{ upload_id: string }>("/api/uploads", { method: "POST", body: form });
}

export function getUpload(id: string) {
  return request<Upload>(`/api/uploads/${encodeURIComponent(id)}`);
}

export function getReviews(id: string, filters: { theme: string; sentiment: string; page: number }) {
  const query = new URLSearchParams({ page: String(filters.page) });
  if (filters.theme) query.set("theme", filters.theme);
  if (filters.sentiment) query.set("sentiment", filters.sentiment);
  return request<ReviewPage>(`/api/uploads/${encodeURIComponent(id)}/reviews?${query}`);
}
