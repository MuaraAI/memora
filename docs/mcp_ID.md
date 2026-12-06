[English](mcp.md) | [Bahasa Indonesia](mcp_ID.md)

# Panduan Server MCP Memora

Memora menyediakan server Model Context Protocol (MCP) melalui **stdio** dan **Streamable HTTP**.

## Menjalankan Server

```bash
# stdio (direkomendasikan untuk Claude Desktop, Cursor, Windsurf)
./memora mcp

# Streamable HTTP
./memora mcp --http 127.0.0.1:8001
```

## Konfigurasi Klien (Claude Desktop / Cursor)

```json
{
  "mcpServers": {
    "memora": {
      "command": "/path/absolut/ke/memora",
      "args": ["mcp"],
      "env": {
        "MEMORA_LLM_API_KEY": "sk-...",
        "MEMORA_DB_PATH": "/path/absolut/ke/memora.db",
        "MEMORA_LANG": "id"
      }
    }
  }
}
```

## Daftar Tool MCP

| Tool | Argumen | Fungsi |
| --- | --- | --- |
| `add_memory` | `text`, `user_id?`, `agent_id?`, `run_id?`, `infer?` | Ekstrak & rekonsiliasi fakta ke dalam memori |
| `search_memories` | `query`, `user_id?`, `agent_id?`, `run_id?`, `limit?`, `threshold?` | Pencarian semantik pada memori tersimpan |
| `get_all_memories` | `user_id?`, `agent_id?`, `run_id?`, `limit?` | Daftar seluruh memori dalam satu scope |
| `update_memory` | `memory_id`, `data` | Perbarui teks memori & hitung ulang embedding |
| `delete_memory` | `memory_id` | Hapus memori berdasarkan ID |
| `memory_history` | `memory_id` | Ambil riwayat audit `ADD` / `UPDATE` / `DELETE` |
