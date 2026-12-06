[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Memora Roadmap

## v0.1.0 — Native MVP (Shipped)
- [x] Core Memory Engine (`add` with `infer=true`/`false`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- [x] Zero-dependency SQLite WAL vector + history store
- [x] OpenAI-compatible HTTP LLM & Embedder clients (`--native` compatible)
- [x] Mem0-compatible REST API (`memora serve`) + optional Bearer auth (`crypto.ct_eq`)
- [x] MCP Server (`memora mcp`, `stdio` & `--http`)
- [x] Runtime bilingual i18n (`en` / `id`) via `MEMORA_LANG`, `memora lang`, and `POST /configure`
- [x] `compare/` benchmark suite (`benchmark.svg`, `bench_mem0.py`, `e2e_live_test.py`) & `skills/memora/SKILL.md`
- [x] Cross-platform Release CI workflow (`.github/workflows/release.yml`: Linux x86_64, macOS arm64, Windows x86_64 `.exe`)

## v0.2.0 — Graph Memory & Reranking (Shipped)
- [x] SQLite `SqliteGraphStore` entity/relation extraction (`entities` & `relations` tables, 1-hop neighborhood search)
- [x] `trait Reranker` + `HybridLexicalReranker` (cosine + lexical token overlap)
- [x] Advanced metadata filter operators (`$in:`, `$gt:`, `$lt:`, `$gte:`, `$lte:`, `$ne:`, `$contains:`)
- [x] REST (`GET /graph`, `POST /graph/search`), MCP (`search_graph`), and CLI (`memora graph`) support

## v0.3.0 — External Adapters & Tooling (Shipped)
- [x] HTTP adapter for Qdrant (`src/store/qdrant.mr`, `MEMORA_QDRANT_URL`)
- [x] Lightweight built-in Web Dashboard UI (`GET /` & `GET /dashboard` on `memora serve`)
- [ ] HTTP adapters for pgvector and Neo4j (optional next expansion)

## v1.0.0 — Production Release Gate
- [ ] Full `compare/` parity & latency report against Mem0 Python across all surfaces
- [ ] Signed cross-platform native releases (Linux x86_64/ARM64, macOS, Windows PE64)
- [ ] Published package on Mora Registry (`mora publish`)
