[English](cli.md) | [Bahasa Indonesia](cli_ID.md)

# Memora CLI & Library Guide

## CLI Commands

```bash
memora serve [--addr 127.0.0.1:8000]     # Start Mem0-compatible REST API server
memora mcp [--http 127.0.0.1:8001]       # Start MCP server (stdio or --http)
memora add <text> --user <id> [--no-infer]
memora search <query> --user <id> [--limit 10]
memora list --user <id> [--limit 100]
memora get <memory_id>
memora update <memory_id> <new_text>
memora delete <memory_id>
memora history <memory_id>
memora reset
memora lang [en|id]                      # Show or persist active language
memora version
memora help [--lang en|id]
```

## Language Switching (`en` / `id`)

- Override per invocation: `./memora help --lang id`
- Persist in SQLite settings: `./memora lang id` (or `MEMORA_LANG=id`)

## Environment Variables

See [.env.example](../.env.example) for all supported variables (`MEMORA_LANG`, `MEMORA_LLM_*`, `MEMORA_EMBED_*`, `MEMORA_DB_PATH`, `MEMORA_ADDR`, `MEMORA_API_KEY`).

## Using Memora as a Mora Library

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
    print(len(mem.get_all(scope, 10)))
}
```
