/**
 * Zero-dependency TypeScript / Node / Bun client for Memora (Mem0-compatible REST API).
 */
export interface MemoraMessage {
  role: string;
  content: string;
}

export class MemoraClient {
  constructor(
    private readonly baseUrl: string = "http://127.0.0.1:8000",
    private readonly apiKey: string = ""
  ) {}

  private async request<T>(method: string, path: string, body?: unknown): Promise<T> {
    const headers: Record<string, string> = { "Content-Type": "application/json" };
    if (this.apiKey) headers["Authorization"] = `Bearer ${this.apiKey}`;
    const res = await fetch(`${this.baseUrl.replace(/\/+$/, "")}${path}`, {
      method,
      headers,
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
    if (!res.ok) throw new Error(`Memora HTTP ${res.status}: ${await res.text()}`);
    return (await res.json()) as T;
  }

  add(messages: MemoraMessage[], opts: Record<string, unknown> = {}) {
    return this.request("POST", "/memories", { messages, ...opts });
  }

  search(query: string, opts: Record<string, unknown> = {}) {
    return this.request("POST", "/search", { query, ...opts });
  }

  getAll(userId: string, limit = 100) {
    return this.request("GET", `/memories?user_id=${encodeURIComponent(userId)}&limit=${limit}`);
  }

  update(memoryId: string, data: string) {
    return this.request("PUT", `/memories/${memoryId}`, { data });
  }

  delete(memoryId: string) {
    return this.request("DELETE", `/memories/${memoryId}`);
  }

  batchUpdate(memories: Array<{ memory_id: string; text: string }>) {
    return this.request("PUT", "/v1/batch", { memories });
  }

  batchDelete(memoryIds: string[]) {
    return this.request(
      "DELETE",
      "/v1/batch",
      { memories: memoryIds.map((memory_id) => ({ memory_id })) }
    );
  }

  feedback(memoryId: string, feedback: "POSITIVE" | "NEGATIVE" | "VERY_NEGATIVE", reason?: string) {
    return this.request("POST", "/feedback", { memory_id: memoryId, feedback, feedback_reason: reason });
  }

  exportMemories(userId: string, format: "json" | "jsonl" = "json") {
    return this.request("POST", "/exports", { user_id: userId, format });
  }

  users() {
    return this.request("GET", "/users");
  }

  summary() {
    return this.request("GET", "/summary");
  }
}
