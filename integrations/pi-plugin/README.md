# Memora for Pi & Oh My Pi (OMP)

One extension package serves both harnesses. The `package.json` declares the
same entry point under `pi.extensions` (Pi) and `omp.extensions` (OMP); OMP
also falls back to `pi.extensions` when `omp` is absent.

## What it does

| Surface | Pi | OMP |
|---|---|---|
| MCP tools (`memora mcp`, 15 tools) | `pi.registerMcpServer("memora", ...)` | same registration, guarded |
| Recall at session start | `session_start` → `memora hook session-start` | same |
| Recall per prompt | `before_agent_start` → `memora hook user-prompt`, injected as a hidden message | same |
| Capture after each run | `agent_end` → `memora hook stop` (last user + assistant pair) | same, skipped in subagents (`ctx.agent.kind === "sub"`) |

All hook calls are fail-open with hard timeouts (recall 8s, capture 15s by
default), so a missing/slow `memora` binary never blocks a turn.

## Prerequisites

Install the `memora` binary first:

```bash
curl -fsSL https://memora.muaraai.com/install.sh | sh
# Windows PowerShell:
# irm https://memora.muaraai.com/install.ps1 | iex
```

## Install

### Pi

From a local checkout (linked, edits apply on reload):

```bash
pi install ./integrations/pi-plugin
# project-local instead of global:
pi install --local ./integrations/pi-plugin
```

Global installs land in `~/.pi/agent/settings.json`; `--local` writes
`.pi/settings.json` in the current project. You can also copy this folder to
`~/.pi/agent/extensions/memora/` — Pi discovers `extensions/*/package.json`
with a `pi.extensions` field.

### Oh My Pi (OMP)

```bash
omp plugin install ./integrations/pi-plugin
# shorter alias:
omp install ./integrations/pi-plugin
```

Local paths are linked, not copied. `omp plugin link <path>` does the same.
Verify with `omp plugin list` (or `/extensions` inside a session), then start
a session and ask the model something it could only know from memory — the
MCP tools (`search_memories`, `add_memory`, ...) should be available.

## Configuration (environment)

| Variable | Default | Meaning |
|---|---|---|
| `MEMORA_BIN` | `memora` | Binary used for `hook` calls and the MCP server command |
| `MEMORA_USER_ID` | `default` | Memory scope; matches the `memora hook` default used by the Claude Code / Cursor plugins |
| `MEMORA_AGENT_ID` | `pi` | Passed to the MCP server env (set `omp` if you prefer per-harness attribution) |
| `MEMORA_RECALL_TIMEOUT_MS` | `8000` | Hard timeout for recall hook calls |
| `MEMORA_CAPTURE_TIMEOUT_MS` | `15000` | Hard timeout for the capture hook |

Extraction on capture follows the binary-side `MEMORA_HOOK_INFER` setting
(same as the other always-on plugins). Set `MEMORA_HOOK_INFER=false` to store
the raw turn text without LLM fact extraction.

## Security & trust model

Pi/OMP extensions are TypeScript modules executed in-process with your
user privileges — there is no sandbox. Treat any extension like code you
run yourself: install from a commit/tag you have reviewed.

What this extension does with that trust:

- Runs **no** install scripts and has **zero dependencies** (`package.json`
  declares no `scripts` and no `dependencies`).
- Spawns exactly two commands, always as argv arrays (never a shell string):
  `<bin> hook <event>` with a JSON payload on stdin, and
  `<bin> mcp` via `registerMcpServer`. `<bin>` defaults to `memora` and is
  only overridable through your own `MEMORA_BIN` env var.
- Makes no network calls itself. Network happens only inside the `memora`
  binary (your configured LLM/embedder providers during extraction/recall)
  and the MCP server it launches.
- Fails open with hard timeouts; a missing or hung binary cannot block or
  crash the session.

Residual risks to know about:

- Recalled memories are injected into the model prompt (hidden message).
  A poisoned memory from an untrusted source could steer the model —
  the same exposure as the Claude Code/Cursor always-on hooks. Only store
  memories from trusted interactions, and review/delete suspicious entries
  with the MCP tools.
- Capture with extraction on (`MEMORA_HOOK_INFER=true`, the default) sends
  the last user/assistant pair to your configured LLM provider. Set
  `MEMORA_HOOK_INFER=false` to keep capture fully local.
