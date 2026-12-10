# Memora Multi-Agent Integrations

Memora provides ready-to-use plugins, MCP configs, and Always-On "Second Brain" lifecycle hooks for every major AI coding agent.

| Agent | Directory | MCP Support | Always-On Hooks |
|---|---|---|---|
| **Claude Code** | [`claude-code-plugin/`](./claude-code-plugin/) | Yes (`memora mcp`) | Yes (`SessionStart`, `UserPromptSubmit`, `Stop`, `PreCompact`, `SessionEnd`) |
| **Google Antigravity** | [`antigravity-plugin/`](./antigravity-plugin/) | Yes (`memora mcp`) | Yes (via `memora hook`) |
| **Cursor** | [`cursor-plugin/`](./cursor-plugin/) | Yes (`memora mcp`) | Yes (`SessionStart`, `UserPromptSubmit`, `Stop`, `PreCompact`, `SessionEnd`) |
| **OpenAI Codex CLI** | [`codex-plugin/`](./codex-plugin/) | Yes (`memora mcp`) | Yes (via `memora hook`) |
| **Kimi CLI** | [`kimi-plugin/`](./kimi-plugin/) | Yes (`memora mcp`) | Optional |
| **OpenCode** | [`opencode-plugin/`](./opencode-plugin/) | Yes (`memora mcp`) | Yes (`memora.js`: `chat.message` recall, `session.idle` capture) |
| **OpenClaw** | [`openclaw/`](./openclaw/) | Yes (`memora mcp`) | Optional |
| **Pi** | [`pi-plugin/`](./pi-plugin/) | Yes (`registerMcpServer` → `memora mcp`) | Yes (`session_start`, `before_agent_start`, `agent_end` via `memora hook`) |
| **Oh My Pi (OMP)** | [`pi-plugin/`](./pi-plugin/) (`omp.extensions`) | Yes (`registerMcpServer` → `memora mcp`) | Yes (same hooks as Pi; skipped in subagents) |
| **DeepSeek Harness (dsh)** | [`deepseek-harness/`](./deepseek-harness/) | Yes (`dsh-mcp-client` bundle → `memora mcp`) | No (explicit MCP tools only) |
| **Hermes Agent** | [`hermes-agent/`](./hermes-agent/) | Via provider tools (`memora_search`/`memora_add`/`memora_list`) | Yes (`MemoryProvider`: `prefetch`/`queue_prefetch`/`sync_turn`) |

## Prerequisites
Install the `memora` binary first:
```bash
curl -fsSL https://memora.muaraai.com/install.sh | sh
```
Or on Windows PowerShell:
```powershell
irm https://memora.muaraai.com/install.ps1 | iex
```
