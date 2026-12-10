[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

All notable changes to **Memora** are documented in this file.

## [1.2.2] - 2026-12-10

### Pi, Oh My Pi (OMP), DeepSeek Harness, OpenCode & Hermes Agent Integrations
- **Pi + OMP Extension (`integrations/pi-plugin/`)**: One package serving both harnesses (`pi.extensions` + `omp.extensions`). Registers the `memora mcp` server for the full 15-tool MCP surface and wires always-on lifecycle hooks through `memora hook`: session-start recall held and injected at `before_agent_start`, per-prompt `user-prompt` recall as a hidden message, and `agent_end` capture via `memora hook stop`. Fail-open with hard timeouts (recall 8s / capture 15s); OMP subagents are skipped.
- **DeepSeek Harness Bundle (`integrations/deepseek-harness/`)**: Cordis bundle (`dsh.bundle.patch` + `cordis.patch.yml`) mounting `memora mcp` through the official `@deepseek-ai/dsh-mcp-client` service, installable per profile with `dsh plugin --profile <name> add`.
- **OpenCode Lifecycle Plugin (`integrations/opencode-plugin/memora.js`)**: V1 plugin wiring `chat.message` recall (synthetic part injection) and `session.idle` capture through `memora hook`, complementing the existing MCP config.
- **Hermes Agent Memory Provider (`integrations/hermes-agent/`)**: Native `MemoryProvider` plugin (standard-library-only Python) over the Memora REST API: cached `prefetch` with background `queue_prefetch` recall, non-blocking `sync_turn` capture, and `memora_search`/`memora_add`/`memora_list` tools. Activate with `memory.provider: memora`.

## [1.2.1] - 2026-12-08

### Auto-Initialized `~/.memora/`, Full `.env`, Always-On Service, Logging & Graph CLI
- **Automatic `~/.memora/` Home Directory**: On first run (or `curl` / binary release install), Memora automatically creates `~/.memora/` with a full OpenAI-compatible `.env` (including every provider, graph, vector store, decision LLM, webhook, and hook option), global `~/.memora/memora.db` SQLite WAL storage, and `~/.memora/logs/`.
- **Graph Memory Enabled by Default + CLI/MCP Export**: `MEMORA_ENABLE_GRAPH=true` by default (with safe JSON parsing guard when `"relations"` is omitted). Added `memora graph [list|search|export] --format json|mermaid|dot` and MCP tool `get_graph_relations`.
- **Always-On Background Service (`memora --service` & `memora service`)**: One-command `systemd --user` (Linux) and `LaunchAgent` (macOS) management via `memora --service` or `memora service <install|start|stop|restart|status|logs|uninstall>`, plus `--service` flag in `install.sh`.
- **Structured File Logging (`MEMORA_LOG_DIR` & `MEMORA_LOG_LEVEL`)**: REST (`memora.log`) and MCP (`mcp.log`) logs written cleanly to `~/.memora/logs/` (never polluting MCP `stdio`), viewable via `memora logs [--lines 50] [--mcp]`.

## [1.2.0] - 2026-12-07

### Zero-Internet Offline AI, `.env` Auto-Load & One-Click Releases
- **Automatic `.env` Loading + `memora init`**: Memora automatically loads `./.env` and `~/.memora/.env` at startup (OS env overrides `.env`). Run `memora init [--mode cloud|ollama|local|gguf]` to generate a ready-to-edit `.env` in 1 second.
- **One-Command Self-Update (`memora upgrade`) + Dashboard Update Check**: Check and upgrade to the latest GitHub Release directly from CLI or via the Web Dashboard header.
- **Zero-Dependency Local Embedder (`MEMORA_EMBED_PROVIDER=local`)**: Pure-Mora L2-normalized word/bigram/char-trigram embeddings (`384` dims, `1.79 ms/doc` ingest, `2.84 ms` search across 50 docs, `0` internet/Docker/Ollama).
- **Native GGUF C ABI (`MEMORA_EMBED_PROVIDER=gguf` & `MEMORA_LLM_PROVIDER=gguf`)**: Dynamic `dlopen`/`LoadLibraryA` `llama.cpp` shim (`src/native/gguf_llama_shim.c`) for local `.gguf` embeddings and chat/extraction.
- **FluxCode-Style Per-OS Release Bundles**: Automated Linux `.tar.gz`, macOS `.tar.gz`, Windows `.zip` (`Install.cmd`), raw binaries, `SHA256SUMS.txt`, and Quickstart release notes.

## [1.1.0] - 2026-12-07

### Performance, Reasoning & Storage Efficiency
- **Compact `q8:` Vector Storage (`src/store/sqlite_vector.mr`)**: Quantizes float vectors to compact hex `q8:` format (`>3x` smaller disk footprint with `>0.999` cosine similarity), while remaining 100% backward-compatible with legacy JSON float arrays.
- **Batch Embeddings (`embed_batch`)**: Sends extracted facts in a single `/v1/embeddings` request with automatic per-item fallback.
- **Empty-Scope Reconciliation Fast-Path**: Skips the redundant reconciliation LLM round-trip when a scope has zero candidate memories and no `custom_update_memory_prompt` (while preserving graph extraction).
- **Reasoning & Optional Dual-Model Decision LLM**: Strips `<think>`/`<thought>` blocks and prose around JSON, adds `MEMORA_LLM_REASONING`, `MEMORA_LLM_JSON_MODE`, `MEMORA_LLM_MAX_TOKENS`, `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms), and optional `MEMORA_DECISION_LLM_*` routing for memory reconciliation.
- **Real-API Benchmark Suite (`compare/bench_real_api.py`, `compare/benchmark_real_api.svg`)**: Secret-free head-to-head benchmark vs Mem0 `v2.2.1` + Qdrant local, synced to `README*.md` and `website/`.

## [1.0.0] - 2026-12-07

### General Availability (GA)
- **Always-On AI Second Brain (`v1.0.0`)**: Single `< 500 KB` (`~498 KB`) native ELF64 binary, `4.45 MB` idle server RSS, `< 10 ms` CLI cold-start, zero Python/Node/Docker required at runtime.
- **Full Mem0 API Parity**: Core reconciliation (`ADD`/`UPDATE`/`DELETE`/`NONE`), `procedural_memory`, custom extraction/update prompts, `includes`/`excludes`, `custom_categories`, batch ops (`PUT/DELETE /v1/batch`), metadata operators, date/category pagination, Graph Memory v2 (1..5 hop BFS + Neo4j), feedback, signed webhooks, JSON/JSONL export/import, users/entities/summary API, and OpenAPI 3.0.3 (`/openapi.json`).
- **4 Surfaces + Multi-Agent Ecosystem**: Mora Library, REST API + Web Dashboard (`GET /`), 14-tool MCP Server (`stdio` & HTTP), Always-On Lifecycle Hooks (`memora hook`), 7 agent plugins (`integrations/`), runnable examples (`examples/`), and updated `website/` + `README.md` / `README_ID.md`.

## [0.8.0] - 2026-12-07

### Added
- **Multi-Agent Integrations Pack (`integrations/`, `marketplace.json`, `.agents/plugins/`, `.kimi-plugin/`)**: Dedicated plugin & MCP configurations for Claude Code, Google Antigravity, Cursor, Codex CLI, Kimi CLI, OpenCode, and OpenClaw.
- **Runnable Examples (`examples/`)**: Added `rest-curl/demo.sh`, zero-dependency `python-client/memora_client.py` and `typescript-client/memora_client.ts`, `vps-remote-hooks/`, and `multi-agent-shared-memory/demo.sh`.
- **Complete Bilingual Docs & LLM Guides**: Added `AGENTS.md`, `CLAUDE.md`, `LLM.md`, `docs/llms.txt`, `docs/providers.md` (`_ID`), `docs/hooks.md` (`_ID`), `docs/parity-matrix.md` (`_ID`), and updated `docs/api.md`, `docs/cli.md`, `docs/mcp.md`, `README.md`, and `README_ID.md`.

## [0.7.0] - 2026-12-07

### Added
- **Memory Export & Import (`src/store/sqlite_export.mr`, REST, MCP, CLI)**: `POST /exports` (JSON & JSONL), `GET /exports/{id}`, `POST /imports`, MCP `export_memories`, and CLI `memora export` / `memora import`.
- **Users, Entities & Project Summary API (`src/store/sqlite_vector.mr`, REST, MCP, CLI)**: `GET /users` (`/v1/entities`), `DELETE /users/{id}`, `DELETE /entities/{type}/{id}`, `GET /summary`, MCP `list_entities`, and CLI `memora users` / `memora summary`.
- **Configurable Custom Categories (`custom_categories`)**: Auto-categorization on `add` (`MEMORA_CUSTOM_CATEGORIES`, per-request `custom_categories`, and `POST /configure`) plus extraction prompt guidance.
- **OpenAPI 3.0.3 Specification (`src/server/openapi.mr`)**: Served live at `GET /openapi.json`.

## [0.6.0] - 2026-12-07

### Added
- **Multi-Provider Embedder Router (`src/embedder/router.mr`)**: Native Ollama (`/api/embeddings`), Gemini (`models/<model>:embedContent`), and OpenAI-compatible embedding presets via `MEMORA_EMBED_PROVIDER`.
- **Cohere Reranker (`src/reranker/cohere.mr`)**: HTTP `/v2/rerank` integration (`MEMORA_RERANKER_PROVIDER=cohere`) with automatic fallback to `HybridLexicalReranker`.
- **Advanced Filtering, Pagination & Category Scopes (`src/memory.mr`, `src/server/rest.mr`)**: `GET /memories` supports `category`, `created_after`, `created_before`, `page`, `page_size`; `DELETE /memories` supports `category`; `add` supports `includes` / `excludes`.
- **Graph Memory v2 (`src/store/sqlite_graph.mr`, `src/store/neo4j.mr`)**: Multi-hop BFS traversal (`max_hops` 1..5), `DELETE /graph/entities/{name}`, `DELETE /graph/relations/{id}`, MCP tools `delete_graph_entity` & `delete_graph_relation`, plus optional Neo4j HTTP Cypher sync.
- **Feedback & Webhook Events (`src/store/sqlite_feedback.mr`, `src/webhook.mr`)**: `POST /feedback` & `GET /feedback` (`POSITIVE | NEGATIVE | VERY_NEGATIVE`), MCP `add_feedback`, and signed `X-Memora-Signature` webhook delivery on `ADD`/`UPDATE`/`DELETE`.

## [0.5.0] - 2026-12-07

### Added
- **Per-Request Custom Prompts (`AddOptions`, REST, MCP, CLI)**: Support `custom_fact_extraction_prompt` and `custom_update_memory_prompt` per request (`POST /memories`, MCP `add_memory`, `memora add --fact-prompt ... --update-prompt ...`).
- **Procedural Memory (`memory_type: "procedural_memory"`)**: Mem0-compatible step-by-step agent execution summarization with `metadata["memory_type"] = "procedural_memory"` and validation for unsupported `memory_type` values.
- **Batch Operations (`batch_update` & `batch_delete`)**: Added core `Memora.batch_update` / `Memora.batch_delete`, REST `PUT /v1/batch` & `DELETE /v1/batch` (plus `/batch`), and MCP tools `batch_update_memories` & `batch_delete_memories`.
- **Anthropic Native LLM Provider (`src/llm/anthropic.mr`, `src/llm/router.mr`)**: Native `/v1/messages` client for Claude (`MEMORA_LLM_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`), selectable via env or `POST /configure` (`llm_provider`).
- **Qdrant & pgvector Runtime Wiring (`src/store/pgvector.mr`, `src/memory.mr`, `src/config.mr`)**: Added `PgVectorStore` (PostgREST/Supabase RPC adapter) and wired `QdrantStore` + `PgVectorStore` into `Memora` (`MEMORA_VECTOR_PROVIDER=sqlite|qdrant|pgvector`) with write-through sync and remote-first search + SQLite hydration fallback.

## [0.4.0] - 2026-12-07

### Added
- **Always-On "Second Brain" Lifecycle Hooks (`src/hooks/runner.mr`, `plugins/memora/hooks/hooks.json`)**:
  - Native `memora hook <session-start|user-prompt|stop|flush>` command for Claude Code, Cursor, Codex, and Antigravity.
  - Automatic recall on `SessionStart` and `UserPromptSubmit`, plus automatic memory extraction & save on `Stop`, `PreCompact`, and `SessionEnd`.
  - Supports both local SQLite mode and remote VPS mode (`MEMORA_REMOTE_URL` + `MEMORA_API_KEY`).

## [0.3.0] - 2026-12-07

### Added
- **Built-in Web Dashboard (`src/server/dashboard.mr`)**: Lightweight, zero-dependency HTML/CSS/JS dashboard served at `GET /` and `GET /dashboard` during `memora serve` (supports Dark/Light theme, EN/ID toggle, Bearer auth, Add/Search/Delete memories, and Graph Relations view).
- **Qdrant HTTP Vector Store Adapter (`src/store/qdrant.mr`)**: Native-compatible (`--native`) Qdrant REST client (`ensure_collection`, `upsert_point`, `search_points`, `delete_point`, `health`) configured via `MEMORA_QDRANT_URL`, `MEMORA_QDRANT_API_KEY`, and `MEMORA_QDRANT_COLLECTION`.
- **One-Line Installers & Vercel Redirects**: Added `install.sh`, `install.ps1`, and `website/vercel.json` (`https://memora.muaraai.com/install.sh`).
- **Multi-Agent Plugins & Auto-Recall Skill**: Added plugin manifests for Claude Code (`.claude-plugin/`), Cursor (`.cursor-plugin/`), Codex (`.codex-plugin/`), and Antigravity (`plugins/memora/antigravity-mcp.json`).
- **VPS Self-Hosting Pack**: Added `Dockerfile`, `docker-compose.yml`, `deploy/memora.service`, `deploy/memora-mcp.service`, `deploy/Caddyfile`, and `docs/deploy.md`.

## [0.2.0] - 2026-12-07

### Added
- **Graph Memory (`src/store/sqlite_graph.mr`)**: SQLite `graph_entities` and `graph_relations` tables with LLM triple extraction (`MEMORA_ENABLE_GRAPH=true`), 1-hop neighborhood search, `GET /graph`, `POST /graph/search`, MCP tool `search_graph`, and CLI `memora graph`.
- **Hybrid Lexical Reranker (`src/reranker/lexical.mr`)**: `trait Reranker` + `HybridLexicalReranker` (`MEMORA_ENABLE_RERANK=true`) combining cosine similarity with query token overlap.
- **Advanced Metadata Filter Operators (`src/store/sqlite_vector.mr`)**: `$ne:`, `$in:`, `$contains:`, `$gt:`, `$lt:`, `$gte:`, and `$lte:` (numeric and lexicographical/ISO-date comparison).
- **Cross-Platform Release CI (`.github/workflows/release.yml`)**: Automated builds for `memora-linux-x86_64`, `memora-macos-arm64`, and `memora-windows-x86_64.exe` with `SHA256SUMS.txt`.

## [0.1.0] - 2026-12-07

### Added
- **Core Memory Engine (`src/memory.mr`)**: Mem0-compatible `add` (`infer=true` fact extraction + `ADD`/`UPDATE`/`DELETE`/`NONE` reconciliation, and `infer=false` direct storage), `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, and `reset` with `user_id`/`agent_id`/`run_id` scoping, metadata filters, and `expiration_date`.
- **Zero-Dependency SQLite Storage (`src/store/`)**: WAL-mode SQLite vector store with pure-Mora cosine similarity and Mem0-compatible `history` audit table.
- **OpenAI-Compatible HTTP Clients (`src/llm/`, `src/embedder/`)**: Native-compatible (`--native`) `http.request_ex` clients supporting OpenAI, OpenRouter, Groq, Ollama, vLLM, and Gemini OpenAI-compat.
- **REST API (`memora serve`)**: 12 Mem0-compatible HTTP endpoints + optional `MEMORA_API_KEY` Bearer authentication (`crypto.ct_eq`) + API key redaction in `GET /configure`.
- **MCP Server (`memora mcp`)**: `stdio` and Streamable HTTP (`--http`) exposing `add_memory`, `search_memories`, `get_all_memories`, `update_memory`, `delete_memory`, and `memory_history`.
- **CLI & Bilingual Runtime (`src/i18n.mr`, `src/main.mr`)**: Runtime `en` / `id` switching via `MEMORA_LANG`, `--lang <en|id>`, `memora lang <en|id>`, and `POST /configure`.
- **Comparison & E2E Suite (`compare/`)**: Measured head-to-head benchmark vs Mem0 Python `SQLiteManager` (`258 KB` ELF64, `2.90 ms` cold-start, `89 ms` vs `311 ms` on 500-memory workload) and live E2E test (`compare/e2e_live_test.py`).
- **Bilingual Docs, Skill & Website**: Complete EN/ID documentation (`docs/`), `skills/memora/SKILL.md`, `DESIGN.md`, SVG logo, and static landing page (`website/`).
