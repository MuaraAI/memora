[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Roadmap Rilis Memora

## v0.1.0 — Native MVP (Dirilis)
- Core engine `Memora[L, E]` (`add`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- SQLite WAL vector + history store bawaan (`db.*`)
- LLM & Embedder HTTP OpenAI-compatible
- REST API kompatibel Mem0 + Bearer auth opsional, server MCP (`stdio` + HTTP), CLI, dan i18n EN/ID

## v0.2.0 — Graph Memory & Reranking (Dirilis)
- SQLite `GraphStore` untuk ekstraksi entitas/relasi + pencarian 1-hop
- `HybridLexicalReranker` + operator filter metadata (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`)
- Suite benchmark head-to-head (`compare/`)

## v0.3.0 — Dashboard, Qdrant & Plugin Multi-Agent (Dirilis)
- Web Dashboard bawaan (`GET /`, `GET /dashboard`)
- Adapter HTTP `QdrantStore`, installer satu baris (`install.sh` / `install.ps1`), paket deploy Docker & systemd VPS

## v0.4.0 — Lifecycle Hooks "Second Brain" Selalu Aktif (Dirilis)
- Perintah native `memora hook <session-start|user-prompt|stop|flush>` (`SessionStart`, `UserPromptSubmit`, `Stop`, `PreCompact`, `SessionEnd`) untuk mode SQLite lokal maupun VPS remote (`MEMORA_REMOTE_URL`)

## v0.5.0 — Custom Prompt, Procedural Memory, Batch, Anthropic & Vector Wiring (Dirilis)
- `custom_fact_extraction_prompt` & `custom_update_memory_prompt` per-request
- `memory_type: "procedural_memory"`
- `PUT/DELETE /v1/batch` + tool MCP batch
- Provider native Anthropic `/v1/messages` (`RuntimeLlm`) serta wiring runtime `PgVectorStore` + `QdrantStore`

## v0.6.0 — Embedder Multi-Provider, Cohere, Graph v2, Feedback & Webhook (Dirilis)
- `RuntimeEmbedder` (OpenAI, Ollama, Gemini) + `CohereReranker`
- Filter kategori/tanggal/paginasi (`GET /memories`) + `includes`/`excludes`
- Traversal graph BFS multi-hop (1..5 hop), `DELETE /graph/entities/{name}`, `DELETE /graph/relations/{id}`, sinkronisasi Neo4j HTTP Cypher
- `POST/GET /feedback` + webhook bertanda tangan `X-Memora-Signature`

## v0.7.0 — Ekspor/Impor, Users/Summary & OpenAPI 3.0.3 (Dirilis)
- `POST /exports` (JSON/JSONL), `GET /exports/{id}`, `POST /imports`, CLI `export`/`import`
- `GET /users`, `DELETE /users/{id}`, `GET /summary`
- Auto-kategorisasi `custom_categories` + `GET /openapi.json`

## v0.8.0 — Ekosistem, Integrasi & Dokumentasi Lengkap (Dirilis)
- `integrations/` untuk 7 AI coding agent + `marketplace.json`, `.agents/plugins/`, `.kimi-plugin/`
- `examples/` (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- `AGENTS.md`, `CLAUDE.md`, `LLM.md`, `docs/llms.txt`, panduan bilingual & matriks parity

## v1.0.0 — Rilis Stabil GA (Dirilis)
- Binary native lintas platform (Linux x86_64, macOS arm64, Windows PE64), binary `< 500 KB` (`498 KB`), RAM idle `4,45 MB`, cold-start `2,79 ms`, parity penuh API Mem0, dan dokumentasi bilingual lengkap.

## v1.1.0 — Performa Real-API, Reasoning & Efisiensi Storage (Dirilis)
- Konfigurasi `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms) untuk LLM reasoning/proxy
- Penyimpanan vektor ringkas `q8:` int8 di SQLite (`>3x` lebih hemat disk, kompatibel mundur dengan array JSON)
- Batch embeddings (`embed_batch`) & fast-path rekonsiliasi scope kosong
- Dukungan LLM reasoning (`<think>`/`<thought>` strip, `MEMORA_LLM_REASONING`, `MEMORA_LLM_MAX_TOKENS`) & dual-model opsional `MEMORA_DECISION_LLM_*`
- Suite benchmark real-API tanpa secret (`compare/bench_real_api.py`, `compare/benchmark_real_api.svg`)

## v1.2.0 — Transport Pooling & Graceful Timeout (Direncanakan)
- HTTP keep-alive / connection pooling antar request `/embeddings` & `/chat/completions` (menunggu dukungan pool `http` di runtime Mora)
- Penanganan `504 Gateway Timeout` JSON tanpa menghentikan proses server REST saat upstream HTTP timeout
