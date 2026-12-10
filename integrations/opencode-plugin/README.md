# Memora for OpenCode

Two pieces, both optional but complementary:

1. **MCP server** (`opencode.json`) — explicit memory tools
   (`add_memory`, `search_memories`, ...) via `memora mcp`.
2. **Lifecycle plugin** (`memora.js`) — always-on recall/capture through
   `memora hook`, mirroring the Claude Code plugin:
   `session.created` → `session-start` recall held for the first prompt,
   `chat.message` → per-prompt `user-prompt` recall injected as a synthetic
   text part, `session.idle` → `stop` capture of the last user/assistant pair.

## Prerequisites

Install the `memora` binary first:

```bash
curl -fsSL https://memora.muaraai.com/install.sh | sh
# Windows PowerShell:
# irm https://memora.muaraai.com/install.ps1 | iex
```

## Install

### MCP tools

Merge `opencode.json` into your project `opencode.json` or
`~/.config/opencode/opencode.json`:

```json
{
  "mcp": {
    "memora": {
      "type": "local",
      "command": ["memora", "mcp"],
      "enabled": true
    }
  }
}
```

### Lifecycle plugin

Copy or symlink `memora.js` into a plugins directory (auto-discovered):

```bash
# global
cp integrations/opencode-plugin/memora.js ~/.config/opencode/plugins/memora.js
# or per project
cp integrations/opencode-plugin/memora.js .opencode/plugins/memora.js
```

All hook calls are fail-open with hard timeouts (recall 8s, capture 15s),
so a missing/slow binary never blocks a turn.

## Configuration (environment)

| Variable | Default | Meaning |
|---|---|---|
| `MEMORA_BIN` | `memora` | Binary used for `hook` calls |
| `MEMORA_USER_ID` | `default` | Memory scope; matches the other always-on plugins |
| `MEMORA_AGENT_ID` | `opencode` | Attribution env for hook subprocesses |
| `MEMORA_RECALL_TIMEOUT_MS` | `8000` | Hard timeout for recall hook calls |
| `MEMORA_CAPTURE_TIMEOUT_MS` | `15000` | Hard timeout for the capture hook |

Extraction on capture follows the binary-side `MEMORA_HOOK_INFER` setting.
