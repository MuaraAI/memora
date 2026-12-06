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

## v0.2.0 — Graph Memory, Reranking & Full Parity Benchmarks (Next)
- [ ] `trait GraphStore` + SQLite entity/relation graph extraction (`entities` & `relations` tables, multi-hop neighborhood search)
- [ ] `trait Reranker` (optional LLM / cross-encoder / score-fusion reranking after vector retrieval)
- [ ] Advanced metadata filter operators (`$in`, `$gt`, `$lt`, `$ne`, `$contains`)
- [ ] Expanded head-to-head `compare/` benchmark suite covering graph queries, reranked search, filtered search, and memory RSS vs Mem0

## v0.3.0 — External Adapters & Tooling
- [ ] HTTP adapters for Qdrant, pgvector, and Neo4j
- [ ] Optional lightweight Web Dashboard UI

## v1.0.0 — Production Release Gate
- [ ] Full `compare/` parity & latency report against Mem0 Python across all surfaces
- [ ] Signed cross-platform native releases (Linux x86_64/ARM64, macOS, Windows PE64)
- [ ] Published package on Mora Registry (`mora publish`)
