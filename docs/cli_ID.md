[English](cli.md) | [Bahasa Indonesia](cli_ID.md)

# Referensi CLI Memora (`v1.2.1`)

```bash
memora init [--global] [--mode openai|ollama|local|gguf] [--force]
memora --service
memora service <install|start|stop|restart|status|logs|uninstall>
memora logs [--lines 50] [--mcp]
memora upgrade
memora serve [--addr 127.0.0.1:8000]
memora mcp [--http 127.0.0.1:8001]
memora hook <session-start|user-prompt|stop|flush> [--input <json>]

memora add <teks> --user <id> [--agent <id>] [--run <id>] [--no-infer] \
  [--memory-type procedural_memory] [--fact-prompt <str>] [--update-prompt <str>] \
  [--includes <str>] [--excludes <str>]
memora search <kueri> --user <id> [--limit 10]
memora list --user <id> [--limit 100]
memora get <memory_id>
memora update <memory_id> <teks_baru>
memora delete <memory_id>
memora history <memory_id>
memora graph [list|search|export] --user <id> [--query <kueri>] [--format json|mermaid|dot] [--limit 50]

memora export [--user <id>] [--agent <id>] [--run <id>] [--format json|jsonl] [--out <file>]
memora import <file.json>
memora users
memora summary
memora reset
memora lang [en|id]
memora version
memora help [--lang en|id]
```
