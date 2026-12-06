---
name: memora
description: Use when integrating, deploying, or developing Memora — MuaraAI's 100% Mora (.mr) Mem0-compatible AI memory layer (REST API, MCP server, CLI, and Mora library).
license: Apache-2.0
---

# Memora AI Memory Layer

**Memora** is an open-source (**Apache-2.0**) Mem0-compatible memory layer written 100% in **Mora (`.mr`)** by **MuaraAI**. It compiles to a single zero-dependency native binary (`mora build --native -o memora`) and exposes a REST server, an MCP server (`stdio` / `--http`), a CLI, and an importable Mora library.

## Install Skill & Plugins

```bash
# Install skill (Antigravity, Claude Code, Cursor, Codex, OpenClaw)
npx skills add MuaraAI/memora

# Or install Memora native binary
curl -fsSL https://memora.muaraai.com/install.sh | sh
```

Plugin manifests are included for **Claude Code** (`.claude-plugin/marketplace.json`), **Cursor** (`.cursor-plugin/marketplace.json`), **Codex** (`.codex-plugin/marketplace.json`), and **Antigravity** (`plugins/memora/antigravity-mcp.json`).

## Auto-Recall & Auto-Remember Protocol (For AI Agents)

When Memora MCP tools are connected:
1. **Auto-Recall (Start of Task)**: Call `search_memories` (and `search_graph` when entity relationships matter) with the active `user_id` before answering user-specific questions, preferences, or project conventions.
2. **Auto-Remember (During Conversation)**: Whenever the user shares durable preferences, architecture decisions, or personal/project facts, call `add_memory` (`infer: true`) so Memora embeds, deduplicates (`ADD`/`UPDATE`/`DELETE`/`NONE`), and stores them automatically.
3. **Remote VPS Mode**: When connecting to a self-hosted VPS (`memora serve` / `memora mcp --http`), always pass `Authorization: Bearer <MEMORA_API_KEY>`.

## Quick Commands

```bash
# Build native binary
mora build --native -o memora

# Start Mem0-compatible REST API
./memora serve --addr 127.0.0.1:8000

# Start MCP server (stdio or Streamable HTTP)
./memora mcp
./memora mcp --http 127.0.0.1:8001

# Switch runtime language (en | id)
./memora lang id
```

## Environment Variables

Copy `.env.example` to `.env` (never hardcode API keys):
- `MEMORA_LANG` (`en` or `id`)
- `MEMORA_LLM_BASE_URL`, `MEMORA_LLM_API_KEY`, `MEMORA_LLM_MODEL`
- `MEMORA_EMBED_BASE_URL`, `MEMORA_EMBED_API_KEY`, `MEMORA_EMBED_MODEL`
- `MEMORA_DB_PATH` (default `./memora.db`)
- `MEMORA_API_KEY` (optional Bearer token for REST endpoints)

## Mora Library Pattern

```text
import "./src/memory.mr"
import "./src/llm/openai_compat.mr"
import "./src/embedder/openai_compat.mr"

fn main() {
    let cfg = MemoraConfig::from_env()
    let mem = create_memora[OpenAiCompatLlm, OpenAiCompatEmbedder](
        cfg,
        OpenAiCompatLlm { config: cfg.llm },
        OpenAiCompatEmbedder { config: cfg.embedder }
    )
    let scope = MemoryScope { user_id: Some("alice"), agent_id: None, run_id: None }
    let hits = mem.search("food preference", scope, {}, 5, 0.2)
    print(hits.is_ok())
}
```

## Documentation Map

- REST API: `docs/api.md` (`docs/api_ID.md`)
- MCP Server: `docs/mcp.md` (`docs/mcp_ID.md`)
- CLI & Library: `docs/cli.md` (`docs/cli_ID.md`)
- Roadmap: `docs/roadmap.md` (`docs/roadmap_ID.md`)
- Mem0 Benchmarks: `compare/README.md` (`compare/README_ID.md`)
