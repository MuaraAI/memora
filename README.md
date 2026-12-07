[English](README.md) | [Bahasa Indonesia](README_ID.md)

<p align="left">
  <img src="website/assets/logo.svg" alt="Memora logo" width="64" height="64" />
</p>

# Memora

**Memora** is a **Mem0-compatible AI memory layer written 100% in [Mora](https://github.com/MuaraAI/Mora) (`.mr`)** by **MuaraAI**.

It compiles into a **single zero-dependency native binary** (`mora build --native`) and can also be imported as a Mora library (`mora.toml`).

## Features

- **Mem0-Compatible Core Engine**: Fact extraction (`infer=true`), LLM reconciliation (`ADD`, `UPDATE`, `DELETE`, `NONE`), direct storage (`infer=false`), semantic search, scoping (`user_id`, `agent_id`, `run_id`), metadata filters, `expiration_date`, and full audit `history`.
- **Zero-Dependency Storage**: Built-in SQLite WAL vector + history store (`db.*`) with pure-Mora cosine similarity.
- **OpenAI-Compatible Providers**: Works with OpenAI, OpenRouter, Groq, Ollama, vLLM, and Gemini OpenAI-compat endpoints via `http.request_ex`.
- **Bilingual Runtime (`en` / `id`)**: Switch CLI & REST API responses between English and Indonesian at runtime via `MEMORA_LANG`, `memora lang <en|id>`, `--lang <en|id>`, or `POST /configure`.
- **3 Surfaces in 1**:
  1. **Mora Library**: `import "./src/memory.mr"`
  2. **REST API (`memora serve`)**: Mem0-compatible HTTP endpoints + optional `MEMORA_API_KEY` Bearer auth.
  3. **MCP Server (`memora mcp`)**: `stdio` and Streamable HTTP (`--http`) for Claude, Cursor, and AI agents.

## Prerequisites & Installation

### Option A: One-Line Prebuilt Binary (Linux / macOS / Windows)

```bash
# Linux (x86_64) & macOS (arm64)
curl -fsSL https://memora.muaraai.com/install.sh | sh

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

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your API key and preferred MEMORA_LANG (en | id)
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
- **Multi-Agent Plugins (`integrations/`)**: [integrations/README.md](integrations/README.md) (Claude Code, Google Antigravity, Cursor, Codex, Kimi CLI, OpenCode, OpenClaw)
- **Runnable Examples (`examples/`)**: [examples/README.md](examples/README.md) (cURL, Python, TypeScript, Remote VPS Hooks, Multi-Agent)
- **LLM & Agent Guides**: [LLM.md](LLM.md) · [AGENTS.md](AGENTS.md) · [docs/llms.txt](docs/llms.txt)
- **Mem0 Comparison & Benchmarks**: [compare/README.md](compare/README.md) ([Bahasa Indonesia](compare/README_ID.md)) — **258 KB** native ELF64 binary, **2.90 ms** cold-start, **89 ms** vs **311 ms** (~3.5x faster than Mem0 Python `SQLiteManager` on 500-memory workload)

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
