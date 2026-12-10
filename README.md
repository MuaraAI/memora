[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="website/assets/logo.svg" alt="Memora logo" width="64" height="64" />
</p>

# Memora (`v1.2.1`)

**Memora** is an **Always-On AI Second Brain** compatible with Mem0 API patterns, written **100% in [Mora](https://github.com/MuaraAI/Mora) (`.mr`)** by **MuaraAI**.

It compiles into **1 single zero-dependency native binary (< 500 KB, ~4.45 MB idle RAM, < 10 ms cold-start, zero Python/Node/Docker required)** — with built-in **REST API, Web Dashboard, OpenAPI 3.0.3, 14 MCP Tools, Lifecycle Hooks, and Bilingual EN/ID**.

## Why Memora? (Measured vs Mem0)

| Metric | Memora (`v1.2.0` Native) | Mem0 (`mem0/` + `server/`) |
|---|---|---|
| **Distribution** | **1 ELF64 binary (~544 KB)** | Python `>=3.10` + FastAPI + Postgres pg17 + Next.js (3 Docker containers) |
| **OS Dependencies (`ldd`)** | `libsqlite3`, `libm`, `libc` only | 8 core pip deps + optional vector/LLM SDKs |
| **Idle Server RAM (`VmRSS`)** | **4.43 MB** (1 thread) | Multi-process Python + Postgres + Node stack |
| **CLI Cold-Start** | **8.52 ms** | **140.31 ms** (`python3` stdlib only, before `mem0ai`) |
| **654-Op SQLite Workload** | **268 ms** (`13.90 MB` peak RSS) | **269 ms** (`21.82 MB` peak RSS) |
| **Token / Disk Savings** | **~50% fewer LLM tokens** on initial turns (`Empty-Scope Fast-Path`) + `embed_batch` + **`q8:` (>3x smaller vectors)** | 2 LLM calls/add + N embed calls + raw JSON/float vectors |

> **Honest trade-off**: Mem0 offers 20+ enterprise vector DB connectors (`Pinecone`, `Weaviate`, `Milvus`, etc.). Memora focuses on the core stack (**SQLite WAL, Qdrant, pgvector/Supabase, Neo4j**) to stay ultra-lightweight and instant-on.

### Zero-Internet Edge Benchmark (`v1.2.0`, `MEMORA_EMBED_PROVIDER=local`)

![Memora v1.2.0 Zero-Internet Edge Benchmark](compare/benchmark_offline_v12.svg)

Tested on `v1.2.0` with 0 internet, 0 Docker, 0 Python, and 0 Ollama (`384-dim` `q8:`): **33.25 ms** startup (**19.0x faster** vs Mem0 `631.8 ms`), **4.43 MB** idle RAM (**24.5x smaller** vs `108.50 MB`), **10.04 MB** peak RAM (**11.1x smaller** vs `111.09 MB`), **4.0 KB** DB for 50 docs, **1.71 ms/doc** ingest (`85.54 ms`), and **2.86 ms** search avg (**5/5 Top-1 accurate**).

### Local-Model Head-to-Head Benchmark (`v1.1.0`, Zero Internet Latency)

![Memora vs Mem0 Local Ollama Benchmark (v1.1.0)](compare/benchmark_local.svg)

Tested locally on `v1.1.0` with Ollama (**`muara-arus-1:latest`** + **`all-minilm`** `384` dims): Memora started in **25.8 ms** (vs **631.8 ms**), used **5.92 MB** peak RAM (vs **111.09 MB**, **18.8x smaller**), finished `add(infer=true)` in **6.62 s** (vs **32.43 s**, **4.9x faster**), and averaged **12.3 ms** search latency (vs **17.1 ms**) while hitting Top-1 accurately on Rust & Neovim queries.

### Real-API Head-to-Head Benchmark (`v1.0.0`)

![Memora vs Mem0 Real-API Benchmark (v1.0.0)](compare/benchmark_real_api.svg)

Tested live on `v1.0.0` with **`gcli/grok-4.5-medium`** + **`openrouter/openai/text-embedding-3-large`** (`3072` dims): Memora started in **27.5 ms** (vs **669.6 ms** for Mem0 Python SDK + Qdrant), held **4.49 MB** idle RAM (vs **108.21 MB**) and **20.82 MB** peak RAM (vs **113.64 MB**), extracted **6 facts** (vs **5**), and hit Top-1 on Indonesian bilingual retrieval. See [compare/README.md](compare/README.md) for the full breakdown (including disk & HTTP keep-alive targets for `v1.1.0`).

## Features

- **Mem0-Compatible Core Engine**: Fact extraction (`infer=true`), LLM reconciliation (`ADD`, `UPDATE`, `DELETE`, `NONE`), direct storage (`infer=false`), `procedural_memory`, per-request `custom_fact_extraction_prompt` & `custom_update_memory_prompt`, `includes`/`excludes`, `custom_categories`, batch ops (`PUT/DELETE /v1/batch`), metadata filters (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`), `expiration_date`, and full audit `history`.
- **Multi-Provider Stack**: LLM (`openai`-compat + native `anthropic`), Embedder (`openai`, `ollama`, `gemini`), Reranker (`lexical`, `cohere`), Vector Stores (`sqlite` WAL, `qdrant`, `pgvector`), Graph Memory v2 (1..5 hop BFS + `neo4j`), `POST /feedback`, signed `X-Memora-Signature` webhooks, and JSON/JSONL `export`/`import`.
- **Bilingual Runtime (`en` / `id`)**: Switch CLI & REST API responses between English and Indonesian at runtime via `MEMORA_LANG`, `memora lang <en|id>`, `--lang <en|id>`, or `POST /configure`.
- **4 Surfaces in 1 Binary**:
  1. **Mora Library**: `import "./src/memory.mr"`
  2. **REST API + Web Dashboard + OpenAPI 3.0.3 (`memora serve`)**: Mem0-compatible HTTP endpoints + embedded UI (`GET /`) + optional `MEMORA_API_KEY` Bearer auth.
  3. **MCP Server (`memora mcp`)**: `stdio` and Streamable HTTP (`--http`) exposing 15 tools (including `search_graph` & `get_graph_relations`) for Claude Code, Antigravity, Cursor, Codex, Kimi, OpenCode, OpenClaw, Pi, Oh My Pi (OMP), DeepSeek Harness, and Hermes Agent.
  4. **Always-On Second Brain Hooks (`memora hook`)**: Automatic recall (`SessionStart`, `UserPromptSubmit`) and capture (`Stop`, `PreCompact`, `SessionEnd`), locally or over HTTPS (`MEMORA_REMOTE_URL`).

## Prerequisites & Installation

### Option A: One-Line Prebuilt Binary (Linux / macOS / Windows)

```bash
# Linux (x86_64) & macOS (arm64) — auto-initializes ~/.memora/ (.env, memora.db, logs/)
curl -fsSL https://memora.muaraai.com/install.sh | sh

# Or install + enable always-on background service (systemd/launchd)
curl -fsSL https://memora.muaraai.com/install.sh | sh -s -- --service
# (Or run anytime after install: memora --service | memora service status | memora logs)

# Windows (x86_64 PowerShell)
irm https://memora.muaraai.com/install.ps1 | iex
```

### Option B: Build from Source (`mora >= 0.5.0`)

Memora is written in Mora (`.mr`). Install the Mora toolchain first (plus `gcc` or `clang` for `--native` builds):

```bash
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version
```

*(Optional)* Install Mora and Memora skills for your AI coding agent:

```bash
npx skills add MuaraAI/Mora
npx skills add MuaraAI/memora
```

### 2. Clone & Build Native Binary

```bash
git clone https://github.com/MuaraAI/memora.git
cd memora
mora test
mora build --native -o memora
./memora version
```

### 3. Configure Environment (Auto-Loaded from `.env`)

```bash
./memora init [--global] [--force] # Creates full .env (or --mode ollama | local | gguf)
./memora --service                   # Install & enable auto-start background service
./memora logs                        # View ~/.memora/logs/memora.log (--mcp for MCP logs)
./memora graph export --format mermaid --user alice  # Export user graph memory
# Edit .env with your API key, or run 100% offline with --mode local
# Update anytime in 1 command: ./memora upgrade
```

### 3. Run REST Server, MCP Server, or CLI

```bash
# REST API
./memora serve --addr 127.0.0.1:8000

# MCP Server (stdio or HTTP)
./memora mcp
./memora mcp --http 127.0.0.1:8001

# CLI & Language Switching
./memora add "I love nasi goreng and build compilers in Mora" --user alice
./memora search "what food does alice like?" --user alice
./memora lang id
```

## Documentation & Ecosystem

- **Documentation Hub**: [docs/README.md](docs/README.md) ([Bahasa Indonesia](docs/README_ID.md))
  - [REST API Reference](docs/api.md) (`GET /openapi.json`)
  - [MCP Server & 14 Tools](docs/mcp.md)
  - [Always-On Second Brain Hooks](docs/hooks.md)
  - [Providers & Backends](docs/providers.md) (OpenAI, Anthropic, Ollama, Gemini, Cohere, Qdrant, pgvector, Neo4j, Webhooks)
  - [CLI & Library Guide](docs/cli.md)
  - [Mem0 vs Memora Parity Matrix](docs/parity-matrix.md)
  - [VPS & Docker Deployment](docs/deploy.md)
  - [Roadmap](docs/roadmap.md)
- **Multi-Agent Plugins (`integrations/`)**: [integrations/README.md](integrations/README.md) (Claude Code, Google Antigravity, Cursor, Codex, Kimi CLI, OpenCode, OpenClaw, Pi, Oh My Pi (OMP), DeepSeek Harness, Hermes Agent)
- **Runnable Examples (`examples/`)**: [examples/README.md](examples/README.md) (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- **LLM & Agent Guides**: [LLM.md](LLM.md) · [AGENTS.md](AGENTS.md) · [docs/llms.txt](docs/llms.txt)
- **Mem0 Comparison & Benchmarks**: [compare/README.md](compare/README.md) ([Bahasa Indonesia](compare/README_ID.md)) — **498 KB** native ELF64 binary, **2.79 ms** cold-start (`compare/run_compare.sh`), **103 ms** vs **339 ms** (~3.3x faster than Mem0 Python `SQLiteManager` on 654-op workload)

![Memora vs Mem0 Benchmark](compare/benchmark.svg)
- **AI Agent Skill**: [skills/memora/SKILL.md](skills/memora/SKILL.md) (`npx skills add MuaraAI/memora`)
- **Design System & Website (`memora.muaraai.com`)**: [DESIGN.md](DESIGN.md) & [website/](website/)

## License & Attribution

Licensed under the **Apache License 2.0** (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

Memora is a clean-room port / derivative work in Mora (`.mr`) inspired by and compatible with **[Mem0](https://github.com/mem0ai/mem0)** (`Copyright 2023 Taranjeet Singh`, Apache License 2.0).

## Support MuaraAI

If Memora helps your projects, you can support ongoing open-source development:
- [Saweria (MuaraAI)](https://saweria.co/MuaraAI)
- [SociaBuzz (MuaraAI)](https://sociabuzz.com/muaraai)
