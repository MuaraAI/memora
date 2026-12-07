[English](parity-matrix.md) | [Bahasa Indonesia](parity-matrix_ID.md)

# Mem0 vs Memora Parity Matrix (`v0.8.0`)

| Feature | Mem0 | Memora (`0.8.0`) |
|---|---|---|
| Fact Extraction & Reconciliation (`ADD/UPDATE/DELETE/NONE`) | Yes | Yes (`src/memory.mr`) |
| Scopes (`user_id`, `agent_id`, `run_id`) | Yes | Yes |
| Metadata Filters (`$ne`, `$in`, `$contains`, `$gte`, `$lte`, `$gt`, `$lt`) | Yes | Yes |
| Category, Date Range & Pagination (`page`, `page_size`) | Yes | Yes |
| `memory_type: "procedural_memory"` | Yes | Yes |
| Per-request `custom_fact_extraction_prompt` & `custom_update_memory_prompt` | Yes | Yes |
| `includes` / `excludes` & `custom_categories` auto-tagging | Yes | Yes |
| Batch Operations (`PUT /v1/batch`, `DELETE /v1/batch`) | Yes | Yes |
| Audit History (`GET /memories/{id}/history`) | Yes | Yes |
| Graph Memory + Multi-hop BFS + Delete Entity/Relation | Yes | Yes |
| Feedback (`POSITIVE`, `NEGATIVE`, `VERY_NEGATIVE`) | Yes | Yes |
| Memory Export (JSON/JSONL) & Import | Yes | Yes |
| Users / Entities / Summary API | Yes | Yes |
| Webhooks (`X-Memora-Signature`) | Yes | Yes |
| LLM Providers (OpenAI-compat, Anthropic native) | Yes | Yes |
| Embedders (OpenAI, Ollama, Gemini) & Rerankers (Lexical, Cohere) | Yes | Yes |
| Vector Stores (SQLite WAL, Qdrant, pgvector) & Graph (SQLite, Neo4j) | Yes | Yes |
| Built-in Web Dashboard + OpenAPI 3.0.3 (`/openapi.json`) | Separate | Built-in (`GET /`, `/openapi.json`) |
| Single Zero-Dependency Native Binary | No (Python/Node) | Yes (100% Mora) |
| Always-On Second Brain Hooks + 14 MCP Tools | Plugin | Native (`memora hook`, `memora mcp`) |
