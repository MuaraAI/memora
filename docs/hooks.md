[English](hooks.md) | [Bahasa Indonesia](hooks_ID.md)

# Always-On "Second Brain" Hooks (`v0.8.0`)

Memora lifecycle hooks run automatically during agent sessions without requiring the agent to manually invoke MCP tools:

| Hook Event | Memora Command | Behavior |
|---|---|---|
| `SessionStart` | `memora hook session-start` | Recalls recent user memories into `additionalContext` |
| `UserPromptSubmit` | `memora hook user-prompt` | Semantic search against the user prompt, injecting relevant context |
| `Stop` | `memora hook stop` | Extracts & reconciles facts from the latest turn |
| `PreCompact` / `SessionEnd` | `memora hook flush` | Flushes remaining conversation context to memory |

## Local vs Remote VPS Mode
- **Local**: Stores directly in `MEMORA_DB_PATH` (`./memora.db`).
- **Remote VPS**: Set `MEMORA_REMOTE_URL=https://memora.yourdomain.com` and `MEMORA_API_KEY=...` so every hook forwards over HTTPS with Bearer auth.
