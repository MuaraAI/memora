# Memora — Complete LLM Reference (`v0.8.0`)

Memora (`https://memora.muaraai.com`) is a Mem0-compatible AI memory layer written 100% in Mora (`.mr`), compiling to a single zero-dependency native binary with embedded SQLite WAL storage, optional Qdrant/pgvector/Neo4j remote backends, REST API, Web Dashboard, MCP server, and Always-On Second Brain lifecycle hooks.

## Quick Install
- **macOS / Linux**: `curl -fsSL https://memora.muaraai.com/install.sh | sh`
- **Windows (PowerShell)**: `irm https://memora.muaraai.com/install.ps1 | iex`
- **Docker**: `docker compose up -d`

## Core Capabilities
1. **Semantic Memory**: `POST /memories`, `POST /search`, `GET /memories`, `PUT /memories/{id}`, `DELETE /memories/{id}`, `GET /memories/{id}/history`, `PUT /v1/batch`, `DELETE /v1/batch`.
2. **Memory Types & Prompts**: `infer=true|false`, `memory_type="procedural_memory"`, `custom_fact_extraction_prompt`, `custom_update_memory_prompt`, `includes`, `excludes`, `custom_categories`.
3. **Filtering & Pagination**: `category`, `created_after`, `created_before`, `page`, `page_size`, plus metadata operators (`$ne:`, `$in:`, `$contains:`, `$gte:`, `$lte:`, `$gt:`, `$lt:`).
4. **Graph Memory**: 1-to-5 hop BFS traversal (`POST /graph/search` with `max_hops`), `GET /graph`, `DELETE /graph/entities/{name}`, `DELETE /graph/relations/{id}`, optional Neo4j Cypher sync.
5. **Feedback, Export/Import & Admin**: `POST /feedback` (`POSITIVE|NEGATIVE|VERY_NEGATIVE`), `POST /exports` (JSON/JSONL), `GET /exports/{id}`, `POST /imports`, `GET /users`, `DELETE /users/{id}`, `GET /summary`, `GET /openapi.json`.
6. **Multi-Provider Stack**:
   - LLM: `openai` (OpenAI, OpenRouter, Groq, Ollama, vLLM, Gemini compat) & `anthropic` (`/v1/messages`).
   - Embedder: `openai`, `ollama` (`/api/embeddings`), `gemini` (`embedContent`).
   - Reranker: `lexical` (hybrid vector + lexical) & `cohere` (`/v2/rerank`).
   - Vector Store: `sqlite` (local WAL), `qdrant` (HTTP), `pgvector` (PostgREST/Supabase RPC).
   - Webhooks: `MEMORA_WEBHOOK_URL` + `MEMORA_WEBHOOK_SECRET` (`X-Memora-Signature: sha256=...`).
7. **Always-On Second Brain Hooks**: `memora hook <session-start|user-prompt|stop|flush>` supports local SQLite or remote VPS (`MEMORA_REMOTE_URL` + `MEMORA_API_KEY`).
8. **MCP Tools (14)**: `add_memory`, `search_memories`, `get_all_memories`, `update_memory`, `delete_memory`, `memory_history`, `search_graph`, `batch_update_memories`, `batch_delete_memories`, `delete_graph_entity`, `delete_graph_relation`, `add_feedback`, `export_memories`, `list_entities`.
