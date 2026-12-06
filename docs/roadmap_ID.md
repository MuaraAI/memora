[English](roadmap.md) | [Bahasa Indonesia](roadmap_ID.md)

# Peta Jalan (Roadmap) Memora

## v0.1.0 — Native MVP (Dirilis)
- [x] Core Memory Engine (`add` dengan `infer=true`/`false`, `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, `reset`)
- [x] SQLite WAL vector + history store tanpa dependensi
- [x] Klien HTTP LLM & Embedder OpenAI-compatible (kompatibel `--native`)
- [x] REST API kompatibel Mem0 (`memora serve`) + autentikasi Bearer opsional (`crypto.ct_eq`)
- [x] Server MCP (`memora mcp`, `stdio` & `--http`)
- [x] Bilingual i18n runtime (`en` / `id`) melalui `MEMORA_LANG`, `memora lang`, dan `POST /configure`
- [x] Suite benchmark `compare/` (`benchmark.svg`, `bench_mem0.py`, `e2e_live_test.py`) & `skills/memora/SKILL.md`
- [x] Workflow Release CI lintas platform (`.github/workflows/release.yml`: Linux x86_64, macOS arm64, Windows x86_64 `.exe`)

## v0.2.0 — Graph Memory & Reranking (Dirilis)
- [x] `SqliteGraphStore` ekstraksi entity/relation graph di SQLite (tabel `graph_entities` & `graph_relations`, pencarian tetangga 1-hop)
- [x] `trait Reranker` + `HybridLexicalReranker` (cosine + kecocokan token leksikal)
- [x] Operator filter metadata lanjutan (`$in:`, `$gt:`, `$lt:`, `$gte:`, `$lte:`, `$ne:`, `$contains:`)
- [x] Dukungan REST (`GET /graph`, `POST /graph/search`), MCP (`search_graph`), dan CLI (`memora graph`)

## v0.3.0 — Adapter Eksternal & Tooling (Dirilis)
- [x] Adapter HTTP untuk Qdrant (`src/store/qdrant.mr`, `MEMORA_QDRANT_URL`)
- [x] Web Dashboard UI ringan bawaan (`GET /` & `GET /dashboard` di `memora serve`)
- [ ] Adapter HTTP untuk pgvector dan Neo4j (ekspansi opsional berikutnya)

## v1.0.0 — Syarat Rilis Produksi
- [ ] Laporan paritas & latensi lengkap dari `compare/` vs Mem0 Python di seluruh fitur
- [ ] Rilis binary native lintas platform bertanda tangan (Linux x86_64/ARM64, macOS, Windows PE64)
- [ ] Publikasi paket ke Mora Registry (`mora publish`)
