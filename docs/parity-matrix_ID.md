[English](parity-matrix.md) | [Bahasa Indonesia](parity-matrix_ID.md)

# Matriks Parity Mem0 vs Memora (`v1.0.0`)

| Fitur | Mem0 | Memora (`1.0.0`) |
|---|---|---|
| Ekstraksi Fakta & Rekonsiliasi (`ADD/UPDATE/DELETE/NONE`) | Ya | Ya (`src/memory.mr`) |
| Scope (`user_id`, `agent_id`, `run_id`) | Ya | Ya |
| Filter Metadata (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`) | Ya | Ya |
| Filter Kategori, Rentang Tanggal & Paginasi (`page`, `page_size`) | Ya | Ya |
| `memory_type: "procedural_memory"` | Ya | Ya |
| Custom Prompt Per-Request (`custom_fact_extraction_prompt`, `custom_update_memory_prompt`) | Ya | Ya |
| `includes` / `excludes` & Auto-Kategorisasi `custom_categories` | Ya | Ya |
| Operasi Batch (`PUT /v1/batch`, `DELETE /v1/batch`) | Ya | Ya |
| Riwayat Audit (`GET /memories/{id}/history`) | Ya | Ya |
| Graph Memory + BFS Multi-hop + Hapus Entitas/Relasi | Ya | Ya |
| Feedback (`POSITIVE`, `NEGATIVE`, `VERY_NEGATIVE`) | Ya | Ya |
| Ekspor Memori (JSON/JSONL) & Impor | Ya | Ya |
| API Users / Entities / Summary | Ya | Ya |
| Webhook (`X-Memora-Signature`) | Ya | Ya |
| Provider LLM (OpenAI-compat, Anthropic native) | Ya | Ya |
| Embedder (OpenAI, Ollama, Gemini) & Reranker (Lexical, Cohere) | Ya | Ya |
| Vector Store (SQLite WAL, Qdrant, pgvector) & Graph (SQLite, Neo4j) | Ya | Ya |
| Web Dashboard Bawaan + OpenAPI 3.0.3 (`/openapi.json`) | Terpisah | Bawaan (`GET /`, `/openapi.json`) |
| Binary Native Tunggal Tanpa Dependensi | Tidak (Python/Node) | Ya (100% Mora) |
| Hook "Second Brain" Selalu Aktif + 14 Tool MCP | Plugin | Native (`memora hook`, `memora mcp`) |
