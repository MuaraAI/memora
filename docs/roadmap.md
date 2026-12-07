[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Memora Release Roadmap

## v0.1.0 — Native MVP (Shipped)
- Core `Memora[L, E]` engine (`add`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- Built-in SQLite WAL vector + history store (`db.*`)
- OpenAI-compatible HTTP LLM & Embedder
- Mem0-compatible REST API + optional Bearer auth, MCP server (`stdio` + HTTP), CLI, and EN/ID i18n

## v0.2.0 — Graph Memory & Reranking (Shipped)
- SQLite `GraphStore` entity/relation extraction + 1-hop neighborhood search
- `HybridLexicalReranker` + advanced metadata filter operators (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`)
- Head-to-head benchmark suite (`compare/`)

## v0.3.0 — Dashboard, Qdrant & Multi-Agent Plugins (Shipped)
- Embedded Web Dashboard (`GET /`, `GET /dashboard`)
- `QdrantStore` HTTP adapter, one-line installers (`install.sh` / `install.ps1`), Docker & systemd VPS deployment pack

## v0.4.0 — Always-On "Second Brain" Lifecycle Hooks (Shipped)
- Native `memora hook <session-start|user-prompt|stop|flush>` (`SessionStart`, `UserPromptSubmit`, `Stop`, `PreCompact`, `SessionEnd`) with local SQLite and remote VPS (`MEMORA_REMOTE_URL`) modes

## v0.5.0 — Prompts, Procedural Memory, Batch, Anthropic & Vector Wiring (Shipped)
- Per-request `custom_fact_extraction_prompt` & `custom_update_memory_prompt`
- `memory_type: "procedural_memory"`
- `PUT/DELETE /v1/batch` + MCP batch tools
- Native Anthropic `/v1/messages` provider (`RuntimeLlm`) and `PgVectorStore` + `QdrantStore` runtime wiring

## v0.6.0 — Multi-Provider Embedders, Cohere, Graph v2, Feedback & Webhooks (Shipped)
- `RuntimeEmbedder` (OpenAI, Ollama, Gemini) + `CohereReranker`
- Category/date-range/pagination filtering (`GET /memories`) + `includes`/`excludes`
- Multi-hop BFS graph traversal (1..5 hops), `DELETE /graph/entities/{name}`, `DELETE /graph/relations/{id}`, Neo4j HTTP Cypher sync
- `POST/GET /feedback` + signed `X-Memora-Signature` webhooks

## v0.7.0 — Export/Import, Users/Summary & OpenAPI 3.0.3 (Shipped)
- JSON/JSONL `POST /exports`, `GET /exports/{id}`, `POST /imports`, CLI `export`/`import`
- `GET /users`, `DELETE /users/{id}`, `GET /summary`
- `custom_categories` auto-tagging + `GET /openapi.json`

## v0.8.0 — Ecosystem, Integrations & Complete Docs (Shipped)
- `integrations/` for 7 AI coding agents + `marketplace.json`, `.agents/plugins/`, `.kimi-plugin/`
- `examples/` (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- `AGENTS.md`, `CLAUDE.md`, `LLM.md`, `docs/llms.txt`, bilingual guides & parity matrix

## v1.0.0 — General Availability (Shipped)
- Cross-platform native binaries (Linux x86_64, macOS arm64, Windows PE64), `< 500 KB` (`498 KB`) binary, `4.45 MB` idle RAM, `2.79 ms` cold-start, full Mem0 API parity, and complete bilingual docs.

## v1.1.0 — Real-API Performance, Reasoning & Storage Efficiency (Shipped)
- Configurable `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms) for reasoning and proxied LLMs
- Compact `q8:` int8 vector storage in SQLite (`>3x` smaller disk footprint, backward-compatible with JSON arrays)
- Batch embeddings (`embed_batch`) & empty-scope reconciliation fast-path
- Reasoning LLM support (`<think>`/`<thought>` stripping, `MEMORA_LLM_REASONING`, `MEMORA_LLM_MAX_TOKENS`) & optional dual-model `MEMORA_DECISION_LLM_*`
- Secret-free real-API benchmark suite (`compare/bench_real_api.py`, `compare/benchmark_real_api.svg`)

## v1.2.0 — Transport Pooling & Graceful Timeouts (Planned)
- HTTP keep-alive / connection pooling across consecutive `/embeddings` and `/chat/completions` calls (requires upstream Mora runtime `http` pool support)
- Non-aborting `504 Gateway Timeout` JSON responses in REST server on upstream HTTP timeouts
