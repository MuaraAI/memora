[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="website/assets/logo.svg" alt="Logo Memora" width="64" height="64" />
</p>

# Memora (`v1.2.1`)

**Memora** adalah **AI Second Brain selalu aktif (Always-On)** yang kompatibel dengan pola API Mem0, ditulis **100% dalam bahasa [Mora](https://github.com/MuaraAI/Mora) (`.mr`)** oleh **MuaraAI**.

Memora dikompilasi menjadi **1 binary native tanpa dependensi (< 500 KB, ~4.45 MB RAM idle, < 10 ms cold-start, tanpa wajib Docker/Python/Node)** — sudah termasuk **REST API, Web Dashboard, OpenAPI 3.0.3, 14 Tool MCP, Lifecycle Hooks, dan Bilingual EN/ID**.

## Kenapa Memora? (Terukur vs Mem0)

| Metrik | Memora (`v1.2.0` Native) | Mem0 (`mem0/` + `server/`) |
|---|---|---|
| **Distribusi** | **1 binary ELF64 (~544 KB)** | Python `>=3.10` + FastAPI + Postgres pg17 + Next.js (3 container Docker) |
| **Dependensi OS (`ldd`)** | Hanya `libsqlite3`, `libm`, `libc` | 8 core pip deps + optional vector/LLM SDK |
| **RAM Server Idle (`VmRSS`)** | **4,43 MB** (1 thread) | Multi-proses Python + Postgres + Node |
| **Cold-Start CLI** | **8,52 ms** | **140,31 ms** (`python3` stdlib saja, belum `mem0ai`) |
| **Beban Uji 654 Operasi** | **268 ms** (`13,90 MB` peak RSS) | **269 ms** (`21,82 MB` peak RSS) |
| **Hemat Token & Disk** | **~50% lebih hemat token LLM** di turn awal (`Empty-Scope Fast-Path`) + `embed_batch` + **`q8:` (>3x lebih kecil)** | 2 call LLM/add + N call embed + vektor mentah |

> **Trade-off jujur**: Mem0 punya 20+ konektor vector DB enterprise (`Pinecone`, `Weaviate`, `Milvus`, dll.). Memora fokus pada stack inti paling populer (**SQLite WAL, Qdrant, pgvector/Supabase, Neo4j**) agar tetap super ringan dan instan.

### Benchmark Edge Tanpa Internet (`v1.2.0`, `MEMORA_EMBED_PROVIDER=local`)

![Benchmark Edge Tanpa Internet Memora v1.2.0](compare/benchmark_offline_v12.svg)

Diuji pada `v1.2.0` dengan 0 internet, 0 Docker, 0 Python, dan 0 Ollama (`384-dim` `q8:`): startup **33,25 ms** (**19,0x lebih cepat** vs Mem0 `631,8 ms`), RAM idle **4,43 MB** (**24,5x lebih hemat** vs `108,50 MB`), RAM puncak **10,04 MB** (**11,1x lebih hemat** vs `111,09 MB`), DB 50 dok **4,0 KB**, ingest **1,71 ms/dok** (`85,54 ms`), dan rata-rata search **2,86 ms** (**5/5 Top-1 akurat**).

### Benchmark Model Lokal Head-to-Head (`v1.1.0`, 0 Internet Latency)

![Benchmark Ollama Lokal Memora vs Mem0 (v1.1.0)](compare/benchmark_local.svg)

Diuji lokal pada `v1.1.0` dengan Ollama (**`muara-arus-1:latest`** + **`all-minilm`** `384` dim): Memora start dalam **25,8 ms** (vs **631,8 ms**), memakai **5,92 MB** RAM puncak (vs **111,09 MB**, **18,8x lebih hemat**), menyelesaikan `add(infer=true)` dalam **6,62 detik** (vs **32,43 detik**, **4,9x lebih cepat**), dan rata-rata search **12,3 ms** (vs **17,1 ms**) dengan Top-1 akurat pada query Rust & Neovim.

### Benchmark Real-API Head-to-Head (`v1.0.0`)

![Benchmark Real-API Memora vs Mem0 (v1.0.0)](compare/benchmark_real_api.svg)

Diuji live pada `v1.0.0` dengan **`gcli/grok-4.5-medium`** + **`openrouter/openai/text-embedding-3-large`** (`3072` dim): Memora start dalam **27,5 ms** (vs **669,6 ms** Mem0 Python SDK + Qdrant), memakai **4,49 MB** RAM idle (vs **108,21 MB**) dan **20,82 MB** RAM puncak (vs **113,64 MB**), mengekstrak **6 fakta** (vs **5**), serta tepat Top-1 pada query bilingual Indonesia. Detail lengkap ada di [compare/README_ID.md](compare/README_ID.md) (termasuk target optimasi disk & HTTP keep-alive di `v1.1.0`).

## Fitur Utama

- **Core Engine Kompatibel Mem0**: Ekstraksi fakta (`infer=true`), rekonsiliasi LLM (`ADD`, `UPDATE`, `DELETE`, `NONE`), penyimpanan langsung (`infer=false`), `procedural_memory`, `custom_fact_extraction_prompt` & `custom_update_memory_prompt` per-request, `includes`/`excludes`, `custom_categories`, batch ops (`PUT/DELETE /v1/batch`), filter metadata (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`), `expiration_date`, dan jejak audit `history`.
- **Stack Multi-Provider**: LLM (`openai`-compat + native `anthropic`), Embedder (`openai`, `ollama`, `gemini`), Reranker (`lexical`, `cohere`), Vector Store (`sqlite` WAL, `qdrant`, `pgvector`), Graph Memory v2 (BFS 1..5 hop + `neo4j`), `POST /feedback`, webhook bertanda tangan `X-Memora-Signature`, serta `export`/`import` JSON/JSONL.
- **Bilingual Runtime (`en` / `id`)**: Ganti bahasa respons CLI & REST API antara Bahasa Inggris dan Bahasa Indonesia secara runtime lewat `MEMORA_LANG`, `memora lang <en|id>`, `--lang <en|id>`, atau `POST /configure`.
- **4 Antarmuka dalam 1 Binary**:
  1. **Library Mora**: `import "./src/memory.mr"`
  2. **REST API + Web Dashboard + OpenAPI 3.0.3 (`memora serve`)**: Endpoint HTTP kompatibel Mem0 + UI bawaan (`GET /`) + autentikasi opsional Bearer `MEMORA_API_KEY`.
  3. **Server MCP (`memora mcp`)**: `stdio` dan Streamable HTTP (`--http`) dengan 15 tool (termasuk `search_graph` & `get_graph_relations`) untuk Claude Code, Antigravity, Cursor, Codex, Kimi, OpenCode, OpenClaw, Pi, Oh My Pi (OMP), dan DeepSeek Harness.
  4. **Hook "Second Brain" Selalu Aktif (`memora hook`)**: Recall otomatis (`SessionStart`, `UserPromptSubmit`) & simpan otomatis (`Stop`, `PreCompact`, `SessionEnd`), lokal maupun via HTTPS (`MEMORA_REMOTE_URL`).

## Prasyarat & Instalasi

### Opsi A: Instalasi Satu Baris Binary Siap Pakai (Linux / macOS / Windows)

```bash
# Linux (x86_64) & macOS (arm64) — otomatis membuat ~/.memora/ (.env, memora.db, logs/)
curl -fsSL https://memora.muaraai.com/install.sh | sh

# Atau install + aktifkan background service always-on (systemd/launchd)
curl -fsSL https://memora.muaraai.com/install.sh | sh -s -- --service
# (Atau aktifkan kapan saja: memora --service | memora service status | memora logs)

# Windows (x86_64 PowerShell)
irm https://memora.muaraai.com/install.ps1 | iex
```

### Opsi B: Build dari Source (`mora >= 0.5.0`)

Memora ditulis dalam bahasa Mora (`.mr`). Instal toolchain Mora terlebih dahulu (serta `gcc` atau `clang` untuk kompilasi `--native`):

```bash
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version
```

*(Opsional)* Instal skill Mora dan Memora untuk AI coding agent Anda:

```bash
npx skills add MuaraAI/Mora
npx skills add MuaraAI/memora
```

### 2. Clone & Kompilasi Binary Native

```bash
git clone https://github.com/MuaraAI/memora.git
cd memora
mora test
mora build --native -o memora
./memora version
```

### 3. Konfigurasi Environment (Otomatis Dibaca dari `.env`)

```bash
./memora init [--global] [--force] # Buat .env lengkap (atau --mode ollama | local | gguf)
./memora --service                   # Pasang & aktifkan background service auto-start
./memora logs                        # Lihat ~/.memora/logs/memora.log (--mcp untuk log MCP)
./memora graph export --format mermaid --user alice  # Ekspor graph memory user
# Isi API key di .env, atau pakai --mode local untuk 100% offline
# Update kapan saja dalam 1 perintah: ./memora upgrade
```

### 3. Jalankan REST Server, MCP Server, atau CLI

```bash
# REST API
./memora serve --addr 127.0.0.1:8000

# MCP Server (stdio atau HTTP)
./memora mcp
./memora mcp --http 127.0.0.1:8001

# CLI & Ganti Bahasa
./memora add "Saya suka nasi goreng dan membangun compiler di Mora" --user alice
./memora search "makanan favorit alice?" --user alice
./memora lang id
```

## Dokumentasi & Ekosistem

- **Pusat Dokumentasi**: [docs/README_ID.md](docs/README_ID.md) ([English](docs/README.md))
  - [Referensi REST API](docs/api_ID.md) (`GET /openapi.json`)
  - [Server & 14 Tool MCP](docs/mcp_ID.md)
  - [Hook "Second Brain" Selalu Aktif](docs/hooks_ID.md)
  - [Provider & Backend](docs/providers_ID.md) (OpenAI, Anthropic, Ollama, Gemini, Cohere, Qdrant, pgvector, Neo4j, Webhook)
  - [Panduan CLI & Library](docs/cli_ID.md)
  - [Matriks Parity Mem0 vs Memora](docs/parity-matrix_ID.md)
  - [Panduan Deploy VPS & Docker](docs/deploy_ID.md)
  - [Roadmap](docs/roadmap_ID.md)
- **Plugin Multi-Agent (`integrations/`)**: [integrations/README.md](integrations/README.md) (Claude Code, Google Antigravity, Cursor, Codex, Kimi CLI, OpenCode, OpenClaw, Pi, Oh My Pi (OMP), DeepSeek Harness)
- **Contoh Kode (`examples/`)**: [examples/README.md](examples/README.md) (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- **Panduan LLM & Agen**: [LLM.md](LLM.md) · [AGENTS.md](AGENTS.md) · [docs/llms.txt](docs/llms.txt)
- **Perbandingan & Benchmark Mem0**: [compare/README_ID.md](compare/README_ID.md) ([English](compare/README.md)) — binary ELF64 native **498 KB**, cold-start **2,79 ms** (`compare/run_compare.sh`), **103 ms** vs **339 ms** (~3,3x lebih cepat dari Mem0 Python `SQLiteManager` pada beban 654 operasi)

![Benchmark Memora vs Mem0](compare/benchmark.svg)
- **Skill AI Agent**: [skills/memora/SKILL.md](skills/memora/SKILL.md) (`npx skills add MuaraAI/memora`)
- **Sistem Desain & Website (`memora.muaraai.com`)**: [DESIGN.md](DESIGN.md) & [website/](website/)

## Lisensi & Atribusi

Dilisensikan di bawah **Apache License 2.0** (lihat [LICENSE](LICENSE) dan [NOTICE](NOTICE)).

Memora adalah clean-room port / karya turunan dalam Mora (`.mr`) yang terinspirasi oleh dan kompatibel dengan **[Mem0](https://github.com/mem0ai/mem0)** (`Copyright 2023 Taranjeet Singh`, Apache License 2.0).

## Dukung MuaraAI

Jika Memora bermanfaat untuk proyek Anda, dukung pengembangan open-source kami melalui:
- [Saweria (MuaraAI)](https://saweria.co/MuaraAI)
- [SociaBuzz (MuaraAI)](https://sociabuzz.com/muaraai)
