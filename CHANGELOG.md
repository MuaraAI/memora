[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

All notable changes to **Memora** are documented in this file.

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
