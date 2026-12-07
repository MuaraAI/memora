[English](providers.md) | [Bahasa Indonesia](providers_ID.md)

# Providers & Backends (`v1.0.0`)

## LLM Providers (`MEMORA_LLM_PROVIDER`)
- `openai` (default) — OpenAI, OpenRouter, Groq, Ollama `/v1`, vLLM, Gemini OpenAI-compat (`MEMORA_LLM_BASE_URL`, `MEMORA_LLM_API_KEY`, `MEMORA_LLM_MODEL`).
- `anthropic` — Native Claude `/v1/messages` (`ANTHROPIC_API_KEY` or `MEMORA_LLM_API_KEY`, default `claude-3-5-haiku-latest`).
- **Reasoning & Decision Models (Optional)**:
  - Set `MEMORA_LLM_REASONING=true` (omits `temperature`/`response_format`, bumps `max_tokens` to `4096`, strips `<think>`/`<thought>` tags), `MEMORA_LLM_JSON_MODE=false`, `MEMORA_LLM_MAX_TOKENS`, and `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms).
  - Split extraction vs reconciliation optionally via `MEMORA_DECISION_LLM_MODEL` (plus optional `_PROVIDER`, `_BASE_URL`, `_API_KEY`, `_REASONING`, `_JSON_MODE`, `_MAX_TOKENS`) so a fast model handles extraction while a stronger decision/reasoning model handles `ADD`/`UPDATE`/`DELETE`.

## Embedding Providers (`MEMORA_EMBED_PROVIDER`)
- `openai` (default) — `/embeddings` (`text-embedding-3-small`).
- `ollama` — Native `/api/embeddings` (`http://127.0.0.1:11434`, `nomic-embed-text`).
- `gemini` — Native `:embedContent` (`GEMINI_API_KEY` or `GOOGLE_API_KEY`, `text-embedding-004`).
- `local` — Zero-dependency pure-Mora offline embedder (L2-normalized word/char-trigram hashing, default `MEMORA_EMBED_DIMS=384`, 0 HTTP calls).
- `gguf` — Native C FFI loader (`ffi.dlopen` for `libllama.so` / `MEMORA_LLAMA_LIB` + `MEMORA_GGUF_PATH`).

## Rerankers (`MEMORA_ENABLE_RERANK=true`)
- `lexical` (default) — Hybrid cosine + lexical overlap (`0.7 * vec + 0.3 * lex`).
- `cohere` — Cohere `/v2/rerank` (`MEMORA_COHERE_API_KEY`, `MEMORA_COHERE_MODEL=rerank-v3.5`), automatically falling back to `lexical` on error or missing key.

## Vector Stores (`MEMORA_VECTOR_PROVIDER`)
- `sqlite` (default) — Local SQLite WAL (`MEMORA_DB_PATH`).
- `qdrant` — Qdrant HTTP REST (`MEMORA_QDRANT_URL`, `MEMORA_QDRANT_API_KEY`, `MEMORA_QDRANT_COLLECTION`).
- `pgvector` — Supabase / PostgREST RPC (`MEMORA_PGVECTOR_URL`, `MEMORA_PGVECTOR_API_KEY`, `MEMORA_PGVECTOR_TABLE`, `MEMORA_PGVECTOR_RPC`).

## Graph Stores (`MEMORA_ENABLE_GRAPH=true`)
- Built-in SQLite entity/relation store with 1..5 hop BFS traversal.
- Optional Neo4j HTTP Cypher sync (`MEMORA_NEO4J_URL`, `MEMORA_NEO4J_TOKEN`, `MEMORA_NEO4J_DATABASE`).

## Webhooks
Set `MEMORA_WEBHOOK_URL` and optional `MEMORA_WEBHOOK_SECRET` to receive signed `POST` callbacks (`X-Memora-Signature: sha256=...`) on `ADD`, `UPDATE`, and `DELETE`.
