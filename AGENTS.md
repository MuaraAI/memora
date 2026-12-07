# AGENTS.md — Memora Repository Guide

This file is the authoritative engineering guide for AI coding agents working in **Memora** (`https://github.com/MuaraAI/memora`), a Mem0-compatible AI memory layer written 100% in **Mora** (`.mr`).

## 1. Architecture & Module Map
- `src/main.mr` — CLI entrypoint (`serve`, `mcp`, `hook`, `add`, `search`, `list`, `get`, `update`, `delete`, `history`, `graph`, `export`, `import`, `users`, `summary`, `reset`, `lang`, `version`).
- `src/config.mr` — Environment & runtime configuration (`MemoraConfig::from_env()`).
- `src/types.mr` — Core schemas (`Message`, `MemoryScope`, `MemoryItem`, `AddOptions`, `ListFilterOptions`, `BatchUpdateReq`, `FeedbackItem`, `ExportRecord`, etc.).
- `src/traits.mr` — Interfaces (`LlmClient`, `Embedder`, `Reranker`).
- `src/prompts.mr` — Mem0-compatible fact extraction, agent extraction, memory reconciliation, graph extraction, procedural memory, and custom prompt builders.
- `src/memory.mr` — Core `Memora[L, E]` engine (`add`, `add_with_options`, `search`, `get_all_filtered`, `batch_update`, `batch_delete`, `export`/`import`, `feedback`, `graph`, `summary`).
- `src/llm/` — `openai_compat.mr`, `anthropic.mr` (`/v1/messages`), and `router.mr` (`RuntimeLlm`).
- `src/embedder/` — `openai_compat.mr` and `router.mr` (`RuntimeEmbedder`: OpenAI, Ollama, Gemini).
- `src/reranker/` — `lexical.mr` (`HybridLexicalReranker`) and `cohere.mr` (`CohereReranker` with lexical fallback).
- `src/store/` — `sqlite_vector.mr`, `sqlite_history.mr`, `sqlite_graph.mr`, `sqlite_feedback.mr`, `sqlite_export.mr`, `qdrant.mr`, `pgvector.mr`, `neo4j.mr`.
- `src/server/` — `rest.mr` (Mem0-compatible HTTP REST API + Bearer auth), `dashboard.mr` (embedded Web UI), `openapi.mr` (`/openapi.json`).
- `src/mcp/server.mr` — MCP server (stdio & HTTP) exposing 14 memory, graph, batch, feedback, and export tools.
- `src/hooks/runner.mr` — Always-On "Second Brain" lifecycle hook runner (`session-start`, `user-prompt`, `stop`, `flush`).
- `src/webhook.mr` — Signed (`X-Memora-Signature: sha256=...`) webhook event dispatcher.
- `src/i18n.mr` — Bilingual (`en` / `id`) CLI and API localization.

## 2. Build, Format, & Test Commands
Always run inside the repo root (`memora/`):
```bash
mora check
mora fmt src/*.mr src/*/*.mr tests/*.mr compare/*.mr --check
mora test
mora build --native -o memora
./memora version
python3 compare/e2e_live_test.py
```

## 3. Coding & Release Rules
- Keep 100% pure Mora in `src/` and `tests/` (no external runtime dependencies).
- Every schema change in `src/types.mr` or `src/config.mr` must update all literal constructors in `src/` and `tests/`.
- Keep `CHANGELOG.md` and `CHANGELOG_ID.md` in sync, and keep all bilingual docs (`*.md` and `*_ID.md`) updated.
- Never commit compiled binaries (`memora`), `.env`, or `*.db` files.
