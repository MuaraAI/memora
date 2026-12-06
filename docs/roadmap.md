[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Memora Roadmap

## v0.1 — Native MVP (Current)
- [x] Core Memory Engine (`add` with `infer=true`/`false`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- [x] Zero-dependency SQLite WAL vector + history store
- [x] OpenAI-compatible HTTP LLM & Embedder clients (`--native` compatible)
- [x] Mem0-compatible REST API (`memora serve`) + optional Bearer auth
- [x] MCP Server (`memora mcp`, `stdio` & `--http`)
- [x] Runtime bilingual i18n (`en` / `id`) via `MEMORA_LANG`, `memora lang`, and `POST /configure`
- [x] `compare/` benchmark suite & `skills/memora/SKILL.md`

## v0.2 — Graph Memory & Reranking
- [ ] `trait GraphStore` + SQLite entity/relation graph extraction
- [ ] Optional LLM / cross-encoder reranker trait
- [ ] Advanced metadata filter operators (`$in`, `$gt`, `$lt`, `$ne`)

## v0.3 — External Adapters & Tooling
- [ ] HTTP adapters for Qdrant, pgvector, and Neo4j
- [ ] Optional lightweight Web Dashboard UI

## v1.0 — Production Release Gate
- [ ] Full `compare/` parity & latency report against Mem0 Python
- [ ] Cross-platform native releases (Linux x86_64/ARM64, macOS, Windows PE64)
- [ ] Published package on Mora Registry (`mora publish`)
