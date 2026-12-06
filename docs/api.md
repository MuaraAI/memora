[English](api.md) | [Bahasa Indonesia](api_ID.md)

# Memora REST API Reference

Start the server:

```bash
./memora serve --addr 127.0.0.1:8000
```

## Authentication

If `MEMORA_API_KEY` is set, all endpoints except `GET /health` require:

```text
Authorization: Bearer <MEMORA_API_KEY>
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Health check (`{"status":"ok","service":"memora","version":"0.1.0"}`) |
| `POST` | `/memories` | Extract & store memories (`messages`, `user_id`/`agent_id`/`run_id`, `metadata`, `infer`, `expiration_date`) |
| `GET` | `/memories` | List memories by scope (`?user_id=...&agent_id=...&run_id=...&limit=100`) |
| `GET` | `/memories/{id}` | Get a single memory by ID |
| `PUT` | `/memories/{id}` | Update memory text (`{"data": "..."}` or `{"text": "..."}`) |
| `DELETE` | `/memories/{id}` | Delete a single memory by ID |
| `DELETE` | `/memories` | Delete all memories in a scope (`?user_id=...`) |
| `GET` | `/memories/{id}/history` | Get audit history (`ADD`, `UPDATE`, `DELETE`) for a memory |
| `POST` | `/search` | Semantic search (`query`, `user_id`/`agent_id`/`run_id`, `filters`, `limit`, `threshold`) |
| `POST` | `/reset` | Reset all memories and history |
| `GET` | `/configure` | Inspect active config (API keys redacted as `***`) |
| `POST` | `/configure` | Update runtime `lang` (`en` \| `id`) and LLM/Embedder settings in SQLite |

## Examples

```bash
# Add memory
curl -s -X POST http://127.0.0.1:8000/memories \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"I love nasi goreng"}],"user_id":"alice"}'

# Search memory
curl -s -X POST http://127.0.0.1:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query":"food preference","user_id":"alice","limit":5}'

# Switch runtime language to Indonesian
curl -s -X POST http://127.0.0.1:8000/configure \
  -H "Content-Type: application/json" \
  -d '{"lang":"id"}'
```
