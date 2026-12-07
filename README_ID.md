[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="website/assets/logo.svg" alt="Logo Memora" width="64" height="64" />
</p>

# Memora

**Memora** adalah **lapisan memori AI yang kompatibel dengan Mem0 dan ditulis 100% dalam bahasa [Mora](https://github.com/MuaraAI/Mora) (`.mr`)** oleh **MuaraAI**.

Memora dapat dikompilasi menjadi **satu binary native tanpa dependensi** (`mora build --native`) sekaligus dapat diimpor sebagai library Mora (`mora.toml`).

## Fitur Utama

- **Core Engine Kompatibel Mem0**: Ekstraksi fakta (`infer=true`), rekonsiliasi LLM (`ADD`, `UPDATE`, `DELETE`, `NONE`), penyimpanan langsung (`infer=false`), pencarian semantik, isolasi scope (`user_id`, `agent_id`, `run_id`), filter metadata, `expiration_date`, dan jejak audit `history`.
- **Storage Tanpa Dependensi**: SQLite WAL vector + history store bawaan (`db.*`) dengan cosine similarity murni di `.mr`.
- **Provider OpenAI-Compatible**: Mendukung OpenAI, OpenRouter, Groq, Ollama, vLLM, dan endpoint Gemini OpenAI-compat melalui `http.request_ex`.
- **Bilingual Runtime (`en` / `id`)**: Ganti bahasa respons CLI & REST API antara Bahasa Inggris dan Bahasa Indonesia secara runtime lewat `MEMORA_LANG`, `memora lang <en|id>`, `--lang <en|id>`, atau `POST /configure`.
- **3 Antarmuka dalam 1 Repo**:
  1. **Library Mora**: `import "./src/memory.mr"`
  2. **REST API (`memora serve`)**: Endpoint HTTP kompatibel Mem0 + autentikasi opsional Bearer `MEMORA_API_KEY`.
  3. **Server MCP (`memora mcp`)**: `stdio` dan Streamable HTTP (`--http`) untuk Claude, Cursor, dan AI agent.

## Prasyarat & Instalasi

### Opsi A: Instalasi Satu Baris Binary Siap Pakai (Linux / macOS / Windows)

```bash
# Linux (x86_64) & macOS (arm64)
curl -fsSL https://memora.muaraai.com/install.sh | sh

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

### 3. Konfigurasi Environment

```bash
cp .env.example .env
# Isi .env dengan API key dan MEMORA_LANG pilihan Anda (en | id)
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
- **Plugin Multi-Agent (`integrations/`)**: [integrations/README.md](integrations/README.md) (Claude Code, Google Antigravity, Cursor, Codex, Kimi CLI, OpenCode, OpenClaw)
- **Contoh Kode (`examples/`)**: [examples/README.md](examples/README.md) (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- **Panduan LLM & Agen**: [LLM.md](LLM.md) · [AGENTS.md](AGENTS.md) · [docs/llms.txt](docs/llms.txt)
- **Perbandingan & Benchmark Mem0**: [compare/README_ID.md](compare/README_ID.md) ([English](compare/README.md)) — binary ELF64 native **258 KB**, cold-start **2,90 ms**, **89 ms** vs **311 ms** (~3,5x lebih cepat dari Mem0 Python `SQLiteManager` pada beban 500 memori)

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
