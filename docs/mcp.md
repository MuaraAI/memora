[English](mcp.md) | [Bahasa Indonesia](mcp_ID.md)

# Memora MCP Server & Tools (`v0.8.0`)

Run via stdio (default for Claude Code, Cursor, Antigravity, Codex, Kimi, OpenCode) or HTTP:
```bash
memora mcp
memora mcp --http 127.0.0.1:8001
```

## 14 Exposed MCP Tools
1. `add_memory` — Extract & store memories (`text`, scope, `infer`, `memory_type`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`).
2. `search_memories` — Semantic search (`query`, scope, `limit`, `threshold`).
3. `get_all_memories` — List memories for a scope.
4. `update_memory` — Update memory text by `memory_id`.
5. `delete_memory` — Delete memory by `memory_id`.
6. `memory_history` — Get audit history for `memory_id`.
7. `search_graph` — Search entity-relationship graph (`query`, scope, `max_hops`, `limit`).
8. `batch_update_memories` — Batch update multiple memories.
9. `batch_delete_memories` — Batch delete multiple memories.
10. `delete_graph_entity` — Delete graph entity and incident relations.
11. `delete_graph_relation` — Delete single graph relation by ID.
12. `add_feedback` — Record `POSITIVE | NEGATIVE | VERY_NEGATIVE` feedback.
13. `export_memories` — Export scope memories as `json` or `jsonl`.
14. `list_entities` — List all distinct users, agents, and runs with counts.
