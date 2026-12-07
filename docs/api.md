[English](api.md) | [Bahasa Indonesia](api_ID.md)

# Memora REST API Reference (`v1.0.0`)

Base URL: `http://127.0.0.1:8000` (set `MEMORA_API_KEY` to require `Authorization: Bearer <key>` on all endpoints except `/`, `/dashboard`, `/health`, and `/openapi.json`).

## Health, Dashboard & OpenAPI
- `GET /` | `GET /dashboard` — Embedded Web Dashboard (HTML).
- `GET /health` — `{"status":"ok","service":"memora","version":"1.0.0"}`
- `GET /openapi.json` — OpenAPI 3.0.3 specification.

## Memories
- `POST /memories` — Extract and store memories (`messages`, `user_id|agent_id|run_id`, `infer`, `metadata`, `expiration_date`, `memory_type="procedural_memory"`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`, `custom_categories`).
- `GET /memories?user_id=<id>&category=<cat>&created_after=<iso>&created_before=<iso>&page=1&page_size=100` — List memories with optional filtering and pagination.
- `DELETE /memories?user_id=<id>&category=<cat>` — Delete all memories in scope (or only matching `category`).
- `GET /memories/{id}` — Get single memory.
- `PUT /memories/{id}` — Update memory (`{"data": "new text"}`).
- `DELETE /memories/{id}` — Delete single memory.
- `GET /memories/{id}/history` — Audit trail (`ADD`, `UPDATE`, `DELETE`).
- `POST /search` — Semantic search (`query`, scope, `filters` with `$ne:`, `$in:`, `$contains:`, `$gte:`, `$lte:`, `$gt:`, `$lt:`, `limit`, `threshold`).
- `PUT /v1/batch` | `PUT /batch` — Batch update (`{"memories": [{"memory_id": "...", "text": "..."}]}`).
- `DELETE /v1/batch` | `DELETE /batch` — Batch delete (`{"memories": [{"memory_id": "..."}]}`).

## Graph Memory
- `GET /graph?user_id=<id>&limit=50` — List graph relations.
- `POST /graph/search` — Multi-hop BFS traversal (`query`, scope, `max_hops` 1..5, `limit`).
- `DELETE /graph/entities/{name}?user_id=<id>` — Delete entity and incident relations.
- `DELETE /graph/relations/{id}` — Delete single relation.

## Feedback, Export / Import, Users & Admin
- `POST /feedback` (`/v1/feedback`) — Submit `POSITIVE | NEGATIVE | VERY_NEGATIVE` feedback with optional `feedback_reason`.
- `GET /feedback?memory_id=<id>` — List feedback for a memory.
- `POST /exports` (`/v1/exports`) — Create JSON or JSONL export (`user_id|agent_id|run_id`, `format`).
- `GET /exports/{id}` (`/v1/exports/{id}`) — Retrieve export record and payload.
- `POST /imports` (`/v1/imports`) — Import `{"memories": [...]}`.
- `GET /users` (`/v1/entities`) — List distinct users, agents, and runs with counts.
- `DELETE /users/{id}` | `DELETE /entities/{type}/{id}` — Delete all memories and graph data for entity.
- `GET /summary` — Project-wide totals (`total_memories`, `total_users`, `total_agents`, `total_runs`, `total_relations`).
- `GET /configure` | `POST /configure` — Read redacted config or persist runtime settings (`lang`, `llm_provider`, `llm_*`, `embed_*`, `enable_graph`, `enable_rerank`, `custom_categories`).
- `POST /reset` — Wipe all stored memories, history, graph, feedback, and exports.
