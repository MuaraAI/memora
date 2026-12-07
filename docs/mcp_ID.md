[English](mcp.md) | [Bahasa Indonesia](mcp_ID.md)

# Server & Tool MCP Memora (`v1.0.0`)

Jalankan via stdio (default untuk Claude Code, Cursor, Antigravity, Codex, Kimi, OpenCode) atau HTTP:
```bash
memora mcp
memora mcp --http 127.0.0.1:8001
```

## 14 Tool MCP yang Tersedia
1. `add_memory` — Ekstrak & simpan memori (`text`, scope, `infer`, `memory_type`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`).
2. `search_memories` — Pencarian semantik (`query`, scope, `limit`, `threshold`).
3. `get_all_memories` — Daftar memori dalam scope.
4. `update_memory` — Perbarui teks memori berdasarkan `memory_id`.
5. `delete_memory` — Hapus memori berdasarkan `memory_id`.
6. `memory_history` — Ambil riwayat audit `memory_id`.
7. `search_graph` — Cari relasi knowledge graph (`query`, scope, `max_hops`, `limit`).
8. `batch_update_memories` — Batch update beberapa memori sekaligus.
9. `batch_delete_memories` — Batch delete beberapa memori sekaligus.
10. `delete_graph_entity` — Hapus entitas graph beserta seluruh relasinya.
11. `delete_graph_relation` — Hapus satu relasi graph berdasarkan ID.
12. `add_feedback` — Catat feedback `POSITIVE | NEGATIVE | VERY_NEGATIVE`.
13. `export_memories` — Ekspor memori scope ke format `json` atau `jsonl`.
14. `list_entities` — Daftar semua user, agent, dan run beserta jumlah memorinya.
