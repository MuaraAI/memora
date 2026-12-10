[English](CHANGELOG.md) | [Bahasa Indonesia](CHANGELOG_ID.md)

# Catatan Perubahan (Changelog)

Seluruh perubahan penting pada **Memora** dicatat dalam berkas ini.

## [1.2.2] - 2026-12-10

### Integrasi Pi, Oh My Pi (OMP), DeepSeek Harness, OpenCode & Hermes Agent
- **Extension Pi + OMP (`integrations/pi-plugin/`)**: Satu package melayani dua harness (`pi.extensions` + `omp.extensions`). Mendaftarkan server `memora mcp` untuk permukaan MCP 15 tool penuh dan menghubungkan hook lifecycle always-on lewat `memora hook`: recall session-start ditahan lalu diinjeksikan di `before_agent_start`, recall per-prompt `user-prompt` sebagai pesan tersembunyi, dan capture `agent_end` via `memora hook stop`. Fail-open dengan timeout keras (recall 8 dtk / capture 15 dtk); subagent OMP dilewati.
- **Bundle DeepSeek Harness (`integrations/deepseek-harness/`)**: Bundle Cordis (`dsh.bundle.patch` + `cordis.patch.yml`) yang memasang `memora mcp` lewat service resmi `@deepseek-ai/dsh-mcp-client`, bisa dipasang per profile dengan `dsh plugin --profile <name> add`.
- **Plugin Lifecycle OpenCode (`integrations/opencode-plugin/memora.js`)**: Plugin V1 yang menghubungkan recall `chat.message` (injeksi synthetic part) dan capture `session.idle` lewat `memora hook`, melengkapi config MCP yang sudah ada.
- **Memory Provider Hermes Agent (`integrations/hermes-agent/`)**: Plugin `MemoryProvider` native (Python standard library saja) di atas REST API Memora: `prefetch` dari cache dengan recall background `queue_prefetch`, capture `sync_turn` non-blocking, dan tool `memora_search`/`memora_add`/`memora_list`. Aktifkan dengan `memory.provider: memora`.

## [1.2.1] - 2026-12-08

### Auto-Init `~/.memora/`, `.env` Lengkap, Service Always-On, Logging & Graph CLI
- **Direktori Home `~/.memora/` Otomatis**: Saat pertama kali dijalankan (atau saat install via `curl` / binary release), Memora otomatis membuat `~/.memora/` berisi `.env` lengkap (default OpenAI-compatible + semua opsi provider, graph, vector store, decision LLM, webhook, dan hooks), DB global `~/.memora/memora.db`, serta `~/.memora/logs/`.
- **Graph Memory Aktif Default + Export CLI/MCP**: `MEMORA_ENABLE_GRAPH=true` secara default (dengan guard parsing JSON jika field `"relations"` tidak ada). Menambahkan `memora graph [list|search|export] --format json|mermaid|dot` serta MCP tool `get_graph_relations`.
- **Service Always-On (`memora --service` & `memora service`)**: Pengelolaan `systemd --user` (Linux) dan `LaunchAgent` (macOS) satu perintah lewat `memora --service` atau `memora service <install|start|stop|restart|status|logs|uninstall>`, serta flag `--service` di `install.sh`.
- **Logging Terstruktur (`MEMORA_LOG_DIR` & `MEMORA_LOG_LEVEL`)**: Log REST (`memora.log`) dan MCP (`mcp.log`) ditulis rapi ke `~/.memora/logs/` (tidak mengganggu `stdio` MCP), bisa dibaca lewat `memora logs [--lines 50] [--mcp]`.

## [1.2.0] - 2026-12-07

### AI Offline Tanpa Internet, Auto-Load `.env` & Rilis Satu-Klik
- **Auto-Load `.env` Otomatis + `memora init`**: Memora otomatis membaca `./.env` dan `~/.memora/.env` saat start (env OS tetap prioritas). Jalankan `memora init [--mode cloud|ollama|local|gguf]` untuk membuat `.env` siap pakai.
- **Self-Update 1 Perintah (`memora upgrade`) + Cek Update Dashboard**: Periksa dan perbarui ke rilis terbaru langsung dari CLI atau tombol di header Web Dashboard.
- **Embedder Lokal Tanpa Dependensi (`MEMORA_EMBED_PROVIDER=local`)**: Embedding pure-Mora (`384` dim, `1,79 ms/dok` ingest, `2,84 ms` search pada 50 dok, `0` internet/Docker/Ollama).
- **Native GGUF C ABI (`MEMORA_EMBED_PROVIDER=gguf` & `MEMORA_LLM_PROVIDER=gguf`)**: Shim `llama.cpp` dinamis (`src/native/gguf_llama_shim.c`) via `dlopen`/`LoadLibraryA` untuk embedding dan chat/ekstraksi `.gguf` lokal.
- **Paket Rilis Per-OS ala FluxCode**: Bundle otomatis Linux `.tar.gz`, macOS `.tar.gz`, Windows `.zip` (`Install.cmd`), binary raw, `SHA256SUMS.txt`, serta panduan Quickstart di halaman rilis.

## [1.1.0] - 2026-12-07

### Performa, Reasoning & Efisiensi Storage
- **Penyimpanan Vektor Ringkas `q8:` (`src/store/sqlite_vector.mr`)**: Mengkuantisasi vektor float ke format hex `q8:` (`>3x` lebih hemat disk dengan cosine similarity `>0.999`), tetap 100% kompatibel mundur dengan array JSON lama.
- **Batch Embeddings (`embed_batch`)**: Mengirim fakta hasil ekstraksi dalam 1 request `/v1/embeddings` dengan fallback otomatis per item.
- **Fast-Path Rekonsiliasi Scope Kosong**: Melewati 1 round-trip LLM rekonsiliasi yang tidak perlu saat scope masih kosong dan tanpa `custom_update_memory_prompt` (ekstraksi graph tetap berjalan).
- **Dukungan Reasoning & Dual-Model Decision LLM Opsional**: Membuang blok `<think>`/`<thought>` dan teks di luar JSON, menambahkan `MEMORA_LLM_REASONING`, `MEMORA_LLM_JSON_MODE`, `MEMORA_LLM_MAX_TOKENS`, `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms), serta routing opsional `MEMORA_DECISION_LLM_*` untuk tahap rekonsiliasi memori.
- **Suite Benchmark Real-API (`compare/bench_real_api.py`, `compare/benchmark_real_api.svg`)**: Benchmark head-to-head tanpa secret melawan Mem0 `v2.2.1` + Qdrant lokal, disinkronkan ke `README*.md` dan `website/`.

## [1.0.0] - 2026-12-07

### Rilis Stabil (GA)
- **AI Second Brain Selalu Aktif (`v1.0.0`)**: 1 binary native ELF64 `< 500 KB` (`~498 KB`), RAM server idle `4.45 MB`, cold-start CLI `< 10 ms`, tanpa wajib Python/Node/Docker.
- **Parity Penuh API Mem0**: Rekonsiliasi inti (`ADD`/`UPDATE`/`DELETE`/`NONE`), `procedural_memory`, custom prompt ekstraksi/update, `includes`/`excludes`, `custom_categories`, batch ops (`PUT/DELETE /v1/batch`), operator metadata, paginasi tanggal/kategori, Graph Memory v2 (BFS 1..5 hop + Neo4j), feedback, webhook bertanda tangan, ekspor/impor JSON/JSONL, API users/entities/summary, dan OpenAPI 3.0.3 (`/openapi.json`).
- **4 Antarmuka + Ekosistem Multi-Agent**: Library Mora, REST API + Web Dashboard (`GET /`), Server MCP 14 tool (`stdio` & HTTP), Lifecycle Hooks selalu aktif (`memora hook`), 7 plugin agent (`integrations/`), contoh kode (`examples/`), serta `website/` & `README_ID.md`.

## [0.8.0] - 2026-12-07

### Ditambahkan
- **Paket Integrasi Multi-Agent (`integrations/`, `marketplace.json`, `.agents/plugins/`, `.kimi-plugin/`)**: Konfigurasi plugin & MCP khusus untuk Claude Code, Google Antigravity, Cursor, Codex CLI, Kimi CLI, OpenCode, dan OpenClaw.
- **Contoh Kode Siap Jalan (`examples/`)**: Menambahkan `rest-curl/demo.sh`, `python-client/memora_client.py` dan `typescript-client/memora_client.ts` tanpa dependensi, `vps-remote-hooks/`, serta `multi-agent-shared-memory/demo.sh`.
- **Dokumentasi Bilingual Lengkap & Panduan LLM**: Menambahkan `AGENTS.md`, `CLAUDE.md`, `LLM.md`, `docs/llms.txt`, `docs/providers.md` (`_ID`), `docs/hooks.md` (`_ID`), `docs/parity-matrix.md` (`_ID`), serta memperbarui `docs/api_ID.md`, `docs/cli_ID.md`, `docs/mcp_ID.md`, `README.md`, dan `README_ID.md`.

## [0.7.0] - 2026-12-07

### Ditambahkan
- **Ekspor & Impor Memori (`src/store/sqlite_export.mr`, REST, MCP, CLI)**: `POST /exports` (JSON & JSONL), `GET /exports/{id}`, `POST /imports`, MCP `export_memories`, serta CLI `memora export` / `memora import`.
- **API Users, Entities & Ringkasan Proyek (`src/store/sqlite_vector.mr`, REST, MCP, CLI)**: `GET /users` (`/v1/entities`), `DELETE /users/{id}`, `DELETE /entities/{type}/{id}`, `GET /summary`, MCP `list_entities`, serta CLI `memora users` / `memora summary`.
- **Kategori Kustom & Auto-Kategorisasi (`custom_categories`)**: Auto-kategorisasi saat `add` (`MEMORA_CUSTOM_CATEGORIES`, `custom_categories` per-request, dan `POST /configure`) beserta panduan prompt ekstraksi.
- **Spesifikasi OpenAPI 3.0.3 (`src/server/openapi.mr`)**: Tersedia langsung di `GET /openapi.json`.

## [0.6.0] - 2026-12-07

### Ditambahkan
- **Router Embedder Multi-Provider (`src/embedder/router.mr`)**: Preset native Ollama (`/api/embeddings`), Gemini (`models/<model>:embedContent`), dan OpenAI-compatible melalui `MEMORA_EMBED_PROVIDER`.
- **Cohere Reranker (`src/reranker/cohere.mr`)**: Integrasi HTTP `/v2/rerank` (`MEMORA_RERANKER_PROVIDER=cohere`) dengan fallback otomatis ke `HybridLexicalReranker`.
- **Filter Lanjutan, Paginasi & Kategori (`src/memory.mr`, `src/server/rest.mr`)**: `GET /memories` mendukung `category`, `created_after`, `created_before`, `page`, `page_size`; `DELETE /memories` mendukung `category`; `add` mendukung `includes` / `excludes`.
- **Graph Memory v2 (`src/store/sqlite_graph.mr`, `src/store/neo4j.mr`)**: Traversal BFS multi-hop (`max_hops` 1..5), `DELETE /graph/entities/{name}`, `DELETE /graph/relations/{id}`, tool MCP `delete_graph_entity` & `delete_graph_relation`, serta sinkronisasi opsional Neo4j HTTP Cypher.
- **Feedback & Webhook Events (`src/store/sqlite_feedback.mr`, `src/webhook.mr`)**: `POST /feedback` & `GET /feedback` (`POSITIVE | NEGATIVE | VERY_NEGATIVE`), MCP `add_feedback`, serta pengiriman webhook bertanda tangan `X-Memora-Signature` saat `ADD`/`UPDATE`/`DELETE`.

## [0.5.0] - 2026-12-07

### Ditambahkan
- **Custom Prompt Per-Request (`AddOptions`, REST, MCP, CLI)**: Mendukung `custom_fact_extraction_prompt` dan `custom_update_memory_prompt` per request (`POST /memories`, MCP `add_memory`, `memora add --fact-prompt ... --update-prompt ...`).
- **Procedural Memory (`memory_type: "procedural_memory"`)**: Ringkasan eksekusi agen langkah-demi-langkah kompatibel Mem0 dengan `metadata["memory_type"] = "procedural_memory"` serta validasi nilai `memory_type`.
- **Operasi Batch (`batch_update` & `batch_delete`)**: Menambahkan `Memora.batch_update` / `Memora.batch_delete`, endpoint REST `PUT /v1/batch` & `DELETE /v1/batch` (serta `/batch`), dan tool MCP `batch_update_memories` & `batch_delete_memories`.
- **Provider LLM Native Anthropic (`src/llm/anthropic.mr`, `src/llm/router.mr`)**: Klien native `/v1/messages` untuk Claude (`MEMORA_LLM_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`), dapat dipilih via env atau `POST /configure` (`llm_provider`).
- **Wiring Runtime Qdrant & pgvector (`src/store/pgvector.mr`, `src/memory.mr`, `src/config.mr`)**: Menambahkan `PgVectorStore` (adapter PostgREST/Supabase RPC) dan menghubungkan `QdrantStore` + `PgVectorStore` ke `Memora` (`MEMORA_VECTOR_PROVIDER=sqlite|qdrant|pgvector`) dengan sinkronisasi write-through dan pencarian remote dengan fallback hidrasi SQLite.

## [0.4.0] - 2026-12-07

### Ditambahkan
- **Lifecycle Hooks "Second Brain" Selalu Aktif (`src/hooks/runner.mr`, `plugins/memora/hooks/hooks.json`)**:
  - Perintah native `memora hook <session-start|user-prompt|stop|flush>` untuk Claude Code, Cursor, Codex, dan Antigravity.
  - Recall otomatis pada `SessionStart` dan `UserPromptSubmit`, serta ekstraksi & simpan memori otomatis pada `Stop`, `PreCompact`, dan `SessionEnd`.
  - Mendukung mode SQLite lokal maupun mode VPS remote (`MEMORA_REMOTE_URL` + `MEMORA_API_KEY`).

## [0.3.0] - 2026-12-07

### Ditambahkan
- **Web Dashboard Bawaan (`src/server/dashboard.mr`)**: Dashboard HTML/CSS/JS ringan tanpa dependensi yang disajikan di `GET /` dan `GET /dashboard` saat `memora serve` (mendukung tema Dark/Light, bahasa EN/ID, Bearer auth, Tambah/Cari/Hapus memori, dan daftar Relasi Graph).
- **Adapter Vector Store HTTP Qdrant (`src/store/qdrant.mr`)**: Klien REST Qdrant kompatibel `--native` (`ensure_collection`, `upsert_point`, `search_points`, `delete_point`, `health`) melalui `MEMORA_QDRANT_URL`, `MEMORA_QDRANT_API_KEY`, dan `MEMORA_QDRANT_COLLECTION`.
- **Installer Satu Baris & Redirect Vercel**: Menambahkan `install.sh`, `install.ps1`, dan `website/vercel.json` (`https://memora.muaraai.com/install.sh`).
- **Plugin Multi-Agent & Skill Auto-Recall**: Menambahkan manifest plugin untuk Claude Code (`.claude-plugin/`), Cursor (`.cursor-plugin/`), Codex (`.codex-plugin/`), dan Antigravity (`plugins/memora/antigravity-mcp.json`).
- **Paket Deploy VPS**: Menambahkan `Dockerfile`, `docker-compose.yml`, `deploy/memora.service`, `deploy/memora-mcp.service`, `deploy/Caddyfile`, dan `docs/deploy_ID.md`.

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
