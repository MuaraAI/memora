[English](api.md) | [Bahasa Indonesia](api_ID.md)

# Referensi REST API Memora (`v0.8.0`)

Base URL: `http://127.0.0.1:8000` (atur `MEMORA_API_KEY` untuk mewajibkan `Authorization: Bearer <key>` pada semua endpoint selain `/`, `/dashboard`, `/health`, dan `/openapi.json`).

## Health, Dashboard & OpenAPI
- `GET /` | `GET /dashboard` — Web Dashboard bawaan (HTML).
- `GET /health` — `{"status":"ok","service":"memora","version":"0.8.0"}`
- `GET /openapi.json` — Spesifikasi OpenAPI 3.0.3.

## Memori
- `POST /memories` — Ekstrak dan simpan memori (`messages`, `user_id|agent_id|run_id`, `infer`, `metadata`, `expiration_date`, `memory_type="procedural_memory"`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`, `custom_categories`).
- `GET /memories?user_id=<id>&category=<cat>&created_after=<iso>&created_before=<iso>&page=1&page_size=100` — Daftar memori dengan filter kategori, tanggal, dan paginasi.
- `DELETE /memories?user_id=<id>&category=<cat>` — Hapus semua memori dalam scope (atau hanya yang cocok dengan `category`).
- `GET /memories/{id}` — Ambil satu memori.
- `PUT /memories/{id}` — Perbarui memori (`{"data": "teks baru"}`).
- `DELETE /memories/{id}` — Hapus satu memori.
- `GET /memories/{id}/history` — Riwayat audit (`ADD`, `UPDATE`, `DELETE`).
- `POST /search` — Pencarian semantik (`query`, scope, `filters` dengan `$ne:`, `$in:`, `$contains:`, `$gte:`, `$lte:`, `$gt:`, `$lt:`, `limit`, `threshold`).
- `PUT /v1/batch` | `PUT /batch` — Batch update (`{"memories": [{"memory_id": "...", "text": "..."}]}`).
- `DELETE /v1/batch` | `DELETE /batch` — Batch delete (`{"memories": [{"memory_id": "..."}]}`).

## Graph Memory
- `GET /graph?user_id=<id>&limit=50` — Daftar relasi graph.
- `POST /graph/search` — Traversal BFS multi-hop (`query`, scope, `max_hops` 1..5, `limit`).
- `DELETE /graph/entities/{name}?user_id=<id>` — Hapus entitas dan seluruh relasinya.
- `DELETE /graph/relations/{id}` — Hapus satu relasi.

## Feedback, Ekspor / Impor, Users & Admin
- `POST /feedback` (`/v1/feedback`) — Kirim feedback `POSITIVE | NEGATIVE | VERY_NEGATIVE` dengan `feedback_reason` opsional.
- `GET /feedback?memory_id=<id>` — Daftar feedback untuk sebuah `memory_id`.
- `POST /exports` (`/v1/exports`) — Buat ekspor JSON atau JSONL (`user_id|agent_id|run_id`, `format`).
- `GET /exports/{id}` (`/v1/exports/{id}`) — Ambil hasil ekspor.
- `POST /imports` (`/v1/imports`) — Impor `{"memories": [...]}`.
- `GET /users` (`/v1/entities`) — Daftar user, agent, dan run beserta jumlah memorinya.
- `DELETE /users/{id}` | `DELETE /entities/{type}/{id}` — Hapus seluruh memori dan graph entitas.
- `GET /summary` — Ringkasan total proyek (`total_memories`, `total_users`, `total_agents`, `total_runs`, `total_relations`).
- `GET /configure` | `POST /configure` — Lihat konfigurasi teredaksi atau ubah pengaturan runtime.
- `POST /reset` — Reset seluruh memori, riwayat, graph, feedback, dan ekspor.
