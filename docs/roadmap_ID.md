[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Peta Jalan (Roadmap) Memora

## v0.1 — Native MVP (Saat Ini)
- [x] Core Memory Engine (`add` dengan `infer=true`/`false`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- [x] SQLite WAL vector + history store tanpa dependensi
- [x] Klien HTTP LLM & Embedder OpenAI-compatible (kompatibel `--native`)
- [x] REST API kompatibel Mem0 (`memora serve`) + autentikasi Bearer opsional
- [x] Server MCP (`memora mcp`, `stdio` & `--http`)
- [x] Bilingual i18n runtime (`en` / `id`) melalui `MEMORA_LANG`, `memora lang`, dan `POST /configure`
- [x] Suite benchmark `compare/` & `skills/memora/SKILL.md`

## v0.2 — Graph Memory & Reranking
- [ ] `trait GraphStore` + ekstraksi entity/relation graph di SQLite
- [ ] Trait reranker opsional (LLM / cross-encoder)
- [ ] Operator filter metadata lanjutan (`$in`, `$gt`, `$lt`, `$ne`)

## v0.3 — Adapter Eksternal & Tooling
- [ ] Adapter HTTP untuk Qdrant, pgvector, dan Neo4j
- [ ] Web Dashboard UI ringan (opsional)

## v1.0 — Syarat Rilis Produksi
- [ ] Laporan paritas & latensi lengkap dari `compare/` vs Mem0 Python
- [ ] Rilis binary native lintas platform (Linux x86_64/ARM64, macOS, Windows PE64)
- [ ] Publikasi paket ke Mora Registry (`mora publish`)
