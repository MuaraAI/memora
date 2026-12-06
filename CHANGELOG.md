[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Changelog

All notable changes to **Memora** are documented in this file.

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
