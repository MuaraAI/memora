[English](mcp.md) | [Bahasa Indonesia](mcp_ID.md)

# Memora MCP Server Guide

Memora exposes a Model Context Protocol (MCP) server over **stdio** and **Streamable HTTP**.

## Running the Server

```bash
# stdio (recommended for Claude Desktop, Cursor, Windsurf)
./memora mcp

# Streamable HTTP
./memora mcp --http 127.0.0.1:8001
```

## Client Configuration (Claude Desktop / Cursor)

```json
{
  "mcpServers": {
    "memora": {
      "command": "/absolute/path/to/memora",
      "args": ["mcp"],
      "env": {
        "MEMORA_LLM_API_KEY": "sk-...",
        "MEMORA_DB_PATH": "/absolute/path/to/memora.db",
        "MEMORA_LANG": "en"
      }
    }
  }
}
```

## Exposed Tools

| Tool | Arguments | Purpose |
| --- | --- | --- |
| `add_memory` | `text`, `user_id?`, `agent_id?`, `run_id?`, `infer?` | Extract & reconcile facts into memory |
| `search_memories` | `query`, `user_id?`, `agent_id?`, `run_id?`, `limit?`, `threshold?` | Semantic search over stored memories |
| `get_all_memories` | `user_id?`, `agent_id?`, `run_id?`, `limit?` | List memories in a scope |
| `update_memory` | `memory_id`, `data` | Overwrite a memory's text & re-embed |
| `delete_memory` | `memory_id` | Delete a memory by ID |
| `memory_history` | `memory_id` | Retrieve `ADD` / `UPDATE` / `DELETE` audit trail |
