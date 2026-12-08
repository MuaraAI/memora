---
name: memora
description: Use when integrating, deploying, or developing Memora — MuaraAI's 100% Mora (.mr) Mem0-compatible AI memory layer (REST API, MCP server, CLI, and Mora library).
license: Apache-2.0
---

# Memora AI Memory Layer (`v1.2.1`)

**Memora** is an open-source (**Apache-2.0**) **Always-On AI Second Brain** compatible with Mem0 API patterns, written 100% in **Mora (`.mr`)** by **MuaraAI**. It compiles to a single `~544 KB` native binary (`4.43 MB` idle RAM, `< 10 ms` cold-start), auto-initializes `~/.memora/` (`.env`, `memora.db`, `logs/`), and exposes a REST API + Web Dashboard + OpenAPI 3.0.3, a 15-tool MCP server (`stdio` / `--http`), Always-On lifecycle hooks (`memora hook`), a CLI (`memora init`, `memora --service`, `memora logs`, `memora graph export`, `memora upgrade`), and an importable Mora library.

- Repository: https://github.com/MuaraAI/memora
- Website & LLM Index: https://memora.muaraai.com/ | https://memora.muaraai.com/llms.txt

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
2. **MCP Tools (15 available)**: Use `search_memories` (plus `search_graph` with `max_hops` and `get_graph_relations`) to recall, `add_memory` (supports `memory_type="procedural_memory"`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`) to store, `batch_update_memories` / `batch_delete_memories`, `delete_graph_entity` / `delete_graph_relation`, `add_feedback`, `export_memories`, and `list_entities`.
3. **Remote VPS Mode**: When connecting to a self-hosted VPS (`memora serve` / `memora mcp --http`), always pass `Authorization: Bearer <MEMORA_API_KEY>`.

## Quick Commands

```bash
# Build native binary
mora build --native -o memora

# Initialize full .env (auto-loaded from ~/.memora/.env or ./.env)
./memora init [--global] [--mode openai|ollama|local|gguf] [--force]

# Install & enable always-on background service (systemd / LaunchAgent)
./memora --service
./memora service status

# View logs (~/.memora/logs/memora.log or mcp.log)
./memora logs [--lines 50] [--mcp]

# Export user graph memory (json | mermaid | dot)
./memora graph export --format mermaid --user alice

# Start Mem0-compatible REST API
./memora serve --addr 127.0.0.1:8000

# Self-update binary to latest GitHub release
./memora upgrade

# Start MCP server (stdio or Streamable HTTP)
./memora mcp
./memora mcp --http 127.0.0.1:8001

# Switch runtime language (en | id)
./memora lang id
```

## Environment Variables

Auto-loaded from `./.env` or `~/.memora/.env` (run `memora init` to generate; never hardcode API keys):
- `MEMORA_LANG` (`en` or `id`)
- `MEMORA_LLM_PROVIDER` (`openai` | `anthropic` | `gguf`), `MEMORA_LLM_BASE_URL`, `MEMORA_LLM_API_KEY`, `MEMORA_LLM_MODEL`, `MEMORA_LLM_GGUF_PATH`
- `MEMORA_LLM_REASONING`, `MEMORA_LLM_JSON_MODE`, `MEMORA_LLM_MAX_TOKENS`, `MEMORA_HTTP_TIMEOUT_MS`
- Optional dual-model reconciliation: `MEMORA_DECISION_LLM_MODEL` (`_PROVIDER`, `_BASE_URL`, `_API_KEY`, `_REASONING`, `_MAX_TOKENS`)
- `MEMORA_EMBED_PROVIDER` (`openai` | `ollama` | `gemini` | `local` | `gguf`), `MEMORA_EMBED_BASE_URL`, `MEMORA_EMBED_API_KEY`, `MEMORA_EMBED_MODEL`, `MEMORA_EMBED_DIMS`, `MEMORA_GGUF_PATH`, `MEMORA_LLAMA_LIB`
- `MEMORA_VECTOR_PROVIDER` (`sqlite` | `qdrant` | `pgvector`), `MEMORA_DB_PATH` (default `~/.memora/memora.db`)
- `MEMORA_LOG_DIR` (default `~/.memora/logs`), `MEMORA_LOG_LEVEL` (`debug` | `info` | `warn` | `error`)
- `MEMORA_RERANKER_PROVIDER` (`lexical` | `cohere`), `MEMORA_ENABLE_GRAPH` (default `true`), `MEMORA_ENABLE_RERANK`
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

- Docs Hub: https://github.com/MuaraAI/memora/blob/main/docs/README.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/README_ID.md))
- REST API: https://github.com/MuaraAI/memora/blob/main/docs/api.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/api_ID.md))
- MCP Server: https://github.com/MuaraAI/memora/blob/main/docs/mcp.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/mcp_ID.md))
- CLI & Library: https://github.com/MuaraAI/memora/blob/main/docs/cli.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/cli_ID.md))
- Providers & Reasoning/Decision LLM: https://github.com/MuaraAI/memora/blob/main/docs/providers.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/providers_ID.md))
- Zero-Internet Edge (`local` & `gguf`): https://github.com/MuaraAI/memora/blob/main/docs/edge-offline.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/edge-offline_ID.md))
- Always-On Hooks: https://github.com/MuaraAI/memora/blob/main/docs/hooks.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/hooks_ID.md))
- Deploy (VPS / Docker): https://github.com/MuaraAI/memora/blob/main/docs/deploy.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/deploy_ID.md))
- Roadmap: https://github.com/MuaraAI/memora/blob/main/docs/roadmap.md ([ID](https://github.com/MuaraAI/memora/blob/main/docs/roadmap_ID.md))
- Mem0 Benchmarks: https://github.com/MuaraAI/memora/blob/main/compare/README.md ([ID](https://github.com/MuaraAI/memora/blob/main/compare/README_ID.md))
- LLM Quick Index: https://github.com/MuaraAI/memora/blob/main/LLM.md | https://github.com/MuaraAI/memora/blob/main/docs/llms.txt
