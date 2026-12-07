# Memora Examples

Runnable examples and zero-dependency clients for Memora:

- [`rest-curl/`](./rest-curl/demo.sh) — Full REST API walkthrough using `curl` (`/health`, `/memories`, `procedural_memory`, `/search`, `/v1/batch`, `/graph/search`, `/feedback`, `/exports`, `/imports`, `/users`, `/summary`, `/openapi.json`).
- [`python-client/`](./python-client/memora_client.py) — Zero-dependency Python stdlib `MemoraClient`.
- [`typescript-client/`](./typescript-client/memora_client.ts) — Zero-dependency TypeScript/Node/Bun `MemoraClient`.
- [`vps-remote-hooks/`](./vps-remote-hooks/README.md) — Connect local laptop Always-On hooks + MCP to a remote VPS Memora server.
- [`multi-agent-shared-memory/`](./multi-agent-shared-memory/demo.sh) — Isolate and share memories across `user_id`, `agent_id`, and `run_id`.
