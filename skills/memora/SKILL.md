---
name: memora
description: Use when integrating, deploying, or developing Memora — MuaraAI's 100% Mora (.mr) Mem0-compatible AI memory layer (REST API, MCP server, CLI, and Mora library).
license: Apache-2.0
---

# Memora AI Memory Layer (`v1.1.0`)

**Memora** is an open-source (**Apache-2.0**) **Always-On AI Second Brain** compatible with Mem0 API patterns, written 100% in **Mora (`.mr`)** by **MuaraAI**. It compiles to a single `< 500 KB` (`498 KB`) native binary (`4.45 MB` idle RAM, `< 10 ms` cold-start) and exposes a REST API + Web Dashboard + OpenAPI 3.0.3, a 14-tool MCP server (`stdio` / `--http`), Always-On lifecycle hooks (`memora hook`), a CLI, and an importable Mora library.

## Install Skill & Plugins

```bash
# Install skill (Antigravity, Claude Code, Cursor, Codex, OpenClaw)
npx skills add MuaraAI/memora

# Or install Memora native binary
curl -fsSL https://memora.muaraai.com/install.sh | sh
```

Plugin manifests are included in `integrations/` and root marketplaces for **Claude Code**, **Google Antigravity**, **Cursor**, **Codex CLI**, **Kimi CLI**, **OpenCode**, and **OpenClaw**.

## Auto-Recall & Auto-Remember Protocol (For AI Agents)

1. **Always-On Hooks (`memora hook`)**: `SessionStart`, `UserPromptSubmit`, `Stop`, `PreCompact`, and `SessionEnd` automatically recall and extract memories (locally or via `MEMORA_REMOTE_URL` + `MEMORA_API_KEY`).
2. **MCP Tools (14 available)**: Use `search_memories` (and `search_graph` with `max_hops`) to recall, `add_memory` (supports `memory_type="procedural_memory"`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`) to store, `batch_update_memories` / `batch_delete_memories`, `delete_graph_entity` / `delete_graph_relation`, `add_feedback`, `export_memories`, and `list_entities`.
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
- `MEMORA_LLM_PROVIDER` (`openai` | `anthropic`), `MEMORA_LLM_BASE_URL`, `MEMORA_LLM_API_KEY`, `MEMORA_LLM_MODEL`
- `MEMORA_EMBED_PROVIDER` (`openai` | `ollama` | `gemini`), `MEMORA_EMBED_BASE_URL`, `MEMORA_EMBED_API_KEY`, `MEMORA_EMBED_MODEL`
- `MEMORA_VECTOR_PROVIDER` (`sqlite` | `qdrant` | `pgvector`), `MEMORA_DB_PATH` (default `./memora.db`)
- `MEMORA_RERANKER_PROVIDER` (`lexical` | `cohere`), `MEMORA_ENABLE_GRAPH`, `MEMORA_ENABLE_RERANK`
- `MEMORA_WEBHOOK_URL`, `MEMORA_WEBHOOK_SECRET`, `MEMORA_CUSTOM_CATEGORIES`
- `MEMORA_API_KEY`, `MEMORA_REMOTE_URL` (for remote VPS hooks + Bearer auth)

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
