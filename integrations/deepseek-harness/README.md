# Memora for DeepSeek Harness (dsh)

A Cordis bundle that mounts `memora mcp` (stdio) into a dsh profile through
the official `@deepseek-ai/dsh-mcp-client` service — the same pattern as the
DSH guide "Memory via MCP". The model gets the full Memora MCP toolset
(add/search/list/update/delete memories, graph queries, feedback, batch ops).

DSH ships no memory server by default, so this bundle is what turns Memora
on. Automatic per-turn recall injection is out of scope here: the
`llm/stream` waterfall is read-only for loop-built requests, so v1.2.2 ships
explicit MCP tools only.

## Prerequisites

Install the `memora` binary first:

```bash
curl -fsSL https://memora.muaraai.com/install.sh | sh
# Windows PowerShell:
# irm https://memora.muaraai.com/install.ps1 | iex
```

## Install

From a local checkout:

```bash
dsh plugin --profile default add ./integrations/deepseek-harness
dsh default            # boot the profile with Memora mounted
```

`dsh plugin add` runs pnpm inside the named profile (initialized on first
use) and appends the bundle to that profile's `dsh.profile.bundles` in
`$DSH_HOME/profiles/<name>/package.json`, so the bundle patch applies on
every boot of that profile. Use `--profile web` (or any other name) to mount
Memora in a different profile instead.

From GitHub (requires network + a package build step — the bundle is plain
JavaScript, no compile needed):

```bash
dsh plugin --profile default add github:MuaraAI/memora//integrations/deepseek-harness
```

### Manual fallback (no bundle install)

Merge the single `insert` patch from `cordis.patch.yml` into
`$DSH_HOME/cordis.patch.yml` (all profiles) or
`$DSH_HOME/profiles/<name>/cordis.patch.yml` (one profile). Do not overwrite
an existing file — it may already contain unrelated user patches. One-off:

```bash
dsh web --patch "$PWD/integrations/deepseek-harness/cordis.patch.yml"
```

## Configuration

The patch passes two env vars to the server process:

| Variable | Value in patch | Meaning |
|---|---|---|
| `MEMORA_USER_ID` | `default` | Memory scope; matches the `memora hook` default used by the other always-on plugins |
| `MEMORA_AGENT_ID` | `dsh` | Attribution for writes made through these tools |

Edit `cordis.patch.yml` in the installed bundle (or your profile patch layer)
to change them. A profile patch row with `id: memora-memory` replaces the
complete `config` of this entry, and `disabled: true` switches it off.
For a remote Memora, switch the entry to `transport: streamable-http` with a
`url` and an `Authorization: Bearer ${credential:MEMORA_API_KEY}` header
instead of `command`/`args`.
