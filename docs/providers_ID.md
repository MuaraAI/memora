[English](providers.md) | [Bahasa Indonesia](providers_ID.md)

# Provider & Backend (`v1.0.0`)

## Provider LLM (`MEMORA_LLM_PROVIDER`)
- `openai` (default) — OpenAI, OpenRouter, Groq, Ollama `/v1`, vLLM, Gemini OpenAI-compat (`MEMORA_LLM_BASE_URL`, `MEMORA_LLM_API_KEY`, `MEMORA_LLM_MODEL`).
- `anthropic` — Native Claude `/v1/messages` (`ANTHROPIC_API_KEY` atau `MEMORA_LLM_API_KEY`, default `claude-3-5-haiku-latest`).
- **Model Reasoning & Decision (Opsional)**:
  - Aktifkan `MEMORA_LLM_REASONING=true` (menghilangkan `temperature`/`response_format`, menaikkan `max_tokens` ke `4096`, dan membuang tag `<think>`/`<thought>`), `MEMORA_LLM_JSON_MODE=false`, `MEMORA_LLM_MAX_TOKENS`, serta `MEMORA_HTTP_TIMEOUT_MS` (default `120000` ms).
  - Pisahkan model ekstraksi vs rekonsiliasi secara opsional lewat `MEMORA_DECISION_LLM_MODEL` (beserta `_PROVIDER`, `_BASE_URL`, `_API_KEY`, `_REASONING`, `_JSON_MODE`, `_MAX_TOKENS` opsional) agar ekstraksi cepat sementara keputusan `ADD`/`UPDATE`/`DELETE` memakai model decision/reasoning.

## Provider Embedding (`MEMORA_EMBED_PROVIDER`)
- `openai` (default) — `/embeddings` (`text-embedding-3-small`).
- `ollama` — Native `/api/embeddings` (`http://127.0.0.1:11434`, `nomic-embed-text`).
- `gemini` — Native `:embedContent` (`GEMINI_API_KEY` atau `GOOGLE_API_KEY`, `text-embedding-004`).
- `local` — Embedder offline pure-Mora tanpa dependensi (hashing word/char-trigram L2-normalized, default `MEMORA_EMBED_DIMS=384`, 0 HTTP).
- `gguf` — Loader C FFI native (`ffi.dlopen` untuk `libllama.so` / `MEMORA_LLAMA_LIB` + `MEMORA_GGUF_PATH`).

## Reranker (`MEMORA_ENABLE_RERANK=true`)
- `lexical` (default) — Hybrid cosine + lexical overlap (`0.7 * vec + 0.3 * lex`).
- `cohere` — Cohere `/v2/rerank` (`MEMORA_COHERE_API_KEY`, `MEMORA_COHERE_MODEL=rerank-v3.5`), otomatis fallback ke `lexical` jika gagal atau key kosong.

## Vector Store (`MEMORA_VECTOR_PROVIDER`)
- `sqlite` (default) — SQLite WAL lokal (`MEMORA_DB_PATH`).
- `qdrant` — Qdrant HTTP REST (`MEMORA_QDRANT_URL`, `MEMORA_QDRANT_API_KEY`, `MEMORA_QDRANT_COLLECTION`).
- `pgvector` — Supabase / PostgREST RPC (`MEMORA_PGVECTOR_URL`, `MEMORA_PGVECTOR_API_KEY`, `MEMORA_PGVECTOR_TABLE`, `MEMORA_PGVECTOR_RPC`).

## Graph Store (`MEMORA_ENABLE_GRAPH=true`)
- Penyimpanan entitas/relasi SQLite bawaan dengan traversal BFS 1..5 hop.
- Sinkronisasi opsional Neo4j HTTP Cypher (`MEMORA_NEO4J_URL`, `MEMORA_NEO4J_TOKEN`, `MEMORA_NEO4J_DATABASE`).

## Webhook
Atur `MEMORA_WEBHOOK_URL` dan `MEMORA_WEBHOOK_SECRET` opsional untuk menerima callback `POST` bertanda tangan (`X-Memora-Signature: sha256=...`) saat `ADD`, `UPDATE`, dan `DELETE`.
