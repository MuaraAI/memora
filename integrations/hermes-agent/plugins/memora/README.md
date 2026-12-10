# Memora Memory Provider for Hermes Agent

A Hermes `MemoryProvider` plugin backed by a Memora REST server
(`memora serve`). Standard library only — no pip dependencies.

## How it maps to Hermes lifecycle

| Hermes hook | Memora behavior |
|---|---|
| `is_available()` | Config-only check (no network), per contract |
| `initialize()` | Resolves base URL / user scope; writes disabled for non-primary agent contexts (subagent/cron/flush) |
| `system_prompt_block()` | Static notice that recall is automatic + tool names |
| `queue_prefetch()` | Background `POST /search` (threshold 0.25, limit 5), cached per session |
| `prefetch()` | Cache only — never network, pops the queued recall |
| `sync_turn()` | Background `POST /memories` with the user/assistant pair (`infer: true`) |
| `on_session_end()` / `shutdown()` | Joins pending background threads (5s budget) |
| Tools | `memora_search`, `memora_add`, `memora_list` → REST `/search`, `/memories` |

All REST calls fail open: if the server is unreachable, recall returns
nothing and writes are dropped instead of breaking the turn.

## Prerequisites

Run a Memora server (local default `http://127.0.0.1:8000`):

```bash
curl -fsSL https://memora.muaraai.com/install.sh | sh
memora serve --addr 127.0.0.1:8000
```

## Install

Copy this directory into your Hermes home (user plugins are discovered from
`$HERMES_HOME/plugins/<name>/`):

```bash
cp -r integrations/hermes-agent/plugins/memora "$HERMES_HOME/plugins/memora"
```

Activate it in Hermes `config.yaml`:

```yaml
memory:
  provider: memora
```

Or run `hermes memory setup` and select `memora`.

## Configuration

Precedence: environment > `memora.json` in the Hermes home (written by
`hermes memory setup` for non-secret fields) > defaults.

| Setting | Env | Default |
|---|---|---|
| Base URL | `MEMORA_URL` | `http://127.0.0.1:8000` |
| User scope | `MEMORA_USER_ID` | `default` |
| Agent attribution | `MEMORA_AGENT_ID` | `hermes` |
| API key (Bearer, only if server auth enabled) | `MEMORA_API_KEY` | — |
| Kill switch | `MEMORA_DISABLE_PROVIDER=1` | off |

Writes carry `agent_id: hermes` and `run_id: <session_id>`, so Hermes
memories stay attributable separately from the Claude Code / Pi hooks,
which write under the same user scope without an agent filter.
