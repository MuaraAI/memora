[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Catatan Perubahan (Changelog)

Seluruh perubahan penting pada **Memora** dicatat dalam berkas ini.

## [0.2.0] - 2026-12-07

### Ditambahkan
- **Graph Memory (`src/store/sqlite_graph.mr`)**: Tabel SQLite `graph_entities` dan `graph_relations` dengan ekstraksi triple LLM (`MEMORA_ENABLE_GRAPH=true`), pencarian tetangga 1-hop, `GET /graph`, `POST /graph/search`, tool MCP `search_graph`, serta CLI `memora graph`.
- **Hybrid Lexical Reranker (`src/reranker/lexical.mr`)**: `trait Reranker` + `HybridLexicalReranker` (`MEMORA_ENABLE_RERANK=true`) yang menggabungkan cosine similarity dengan kecocokan token kueri.
- **Operator Filter Metadata Lanjutan (`src/store/sqlite_vector.mr`)**: `$ne:`, `$in:`, `$contains:`, `$gt:`, `$lt:`, `$gte:`, dan `$lte:` (perbandingan numerik maupun string/ISO-date).
- **Release CI Lintas Platform (`.github/workflows/release.yml`)**: Build otomatis untuk `memora-linux-x86_64`, `memora-macos-arm64`, dan `memora-windows-x86_64.exe` beserta `SHA256SUMS.txt`.

## [0.1.0] - 2026-12-07

### Ditambahkan
- **Core Memory Engine (`src/memory.mr`)**: Operasi kompatibel Mem0 `add` (`infer=true` ekstraksi fakta + rekonsiliasi `ADD`/`UPDATE`/`DELETE`/`NONE`, dan `infer=false` simpan langsung), `search`, `get`, `get_all`, `update`, `delete`, `delete_all`, `history`, dan `reset` dengan isolasi scope `user_id`/`agent_id`/`run_id`, filter metadata, dan `expiration_date`.
- **Storage SQLite Tanpa Dependensi (`src/store/`)**: Vector store SQLite mode WAL dengan cosine similarity murni di `.mr` serta tabel audit `history` kompatibel Mem0.
- **Klien HTTP OpenAI-Compatible (`src/llm/`, `src/embedder/`)**: Klien `http.request_ex` yang lolos kompilasi `--native` untuk OpenAI, OpenRouter, Groq, Ollama, vLLM, dan Gemini OpenAI-compat.
- **REST API (`memora serve`)**: 12 endpoint HTTP kompatibel Mem0 + autentikasi opsional Bearer `MEMORA_API_KEY` (`crypto.ct_eq`) + penyamaran key di `GET /configure`.
- **Server MCP (`memora mcp`)**: `stdio` dan Streamable HTTP (`--http`) dengan 6 tool (`add_memory`, `search_memories`, `get_all_memories`, `update_memory`, `delete_memory`, `memory_history`).
- **CLI & Bilingual Runtime (`src/i18n.mr`, `src/main.mr`)**: Ganti bahasa `en` / `id` via `MEMORA_LANG`, `--lang <en|id>`, `memora lang <en|id>`, dan `POST /configure`.
- **Suite Perbandingan & E2E (`compare/`)**: Benchmark terukur vs Mem0 Python `SQLiteManager` (`258 KB` ELF64, `2,90 ms` cold-start, `89 ms` vs `311 ms` pada 500 memori) dan uji live E2E (`compare/e2e_live_test.py`).
- **Dokumentasi Bilingual, Skill & Website**: Dokumentasi EN/ID lengkap (`docs/`), `skills/memora/SKILL.md`, `DESIGN.md`, logo SVG, dan landing page statis (`website/`).
