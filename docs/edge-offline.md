[English](edge-offline.md) | [Bahasa Indonesia](edge-offline_ID.md)

# Zero-Internet Edge Setup (`MEMORA_EMBED_PROVIDER=local` & `gguf`)

Memora can run **100% offline** in a single `~520 KB` native binary with **zero internet access, zero Docker, zero Python, and zero Ollama daemon** required.

## Mode 1: Pure-Mora Zero-Dependency Offline (`local`)

Ideal for edge devices, air-gapped servers, and instant CLI/MCP/Hook memory without downloading any model files:

```bash
export MEMORA_EMBED_PROVIDER=local
export MEMORA_EMBED_DIMS=384
export MEMORA_ENABLE_RERANK=true
export MEMORA_DB_PATH=./memora_offline.db

# Start REST server + Web Dashboard
./memora serve --addr 127.0.0.1:8000

# Or store & search directly from CLI (use --no-infer when no LLM is running)
./memora add "Deploy single binary on Ubuntu with SQLite WAL" --user alice --no-infer
./memora search "Ubuntu SQLite deployment" --user alice
```

In `local` mode, Memora computes deterministic L2-normalized word, bigram, and char-trigram embeddings in-process (`< 0.1 ms`), quantizes vectors with `q8:` in SQLite WAL, and combines cosine similarity with `HybridLexicalReranker` (`0.7 * vec + 0.3 * lex`).

## Mode 2: Local Neural GGUF via `llama.cpp` C FFI (`gguf`)

If you have `libllama.so` / `libllama.dylib` / `llama.dll` (e.g., from `llama.cpp` or Ollama's `/usr/local/lib/ollama/libllama.so`) and local `.gguf` model files (embeddings and/or LLM):

```bash
export MEMORA_EMBED_PROVIDER=gguf
export MEMORA_GGUF_PATH=/path/to/all-minilm-l6-v2.gguf
export MEMORA_LLM_PROVIDER=gguf
export MEMORA_LLM_GGUF_PATH=/path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf
export MEMORA_LLAMA_LIB=/usr/local/lib/ollama/libllama.so
export MEMORA_EMBED_DIMS=384

./memora serve --addr 127.0.0.1:8000
```

Memora dynamically loads `libllama.so` via `dlopen` (`src/native/gguf_llama_shim.c`), caches the model/context in memory, tokenizes & decodes via `llama_decode`, and stores L2-normalized `q8:` vectors in SQLite.

## Offline Benchmark

Run the zero-HTTP offline benchmark locally:

```bash
python3 compare/bench_offline_local.py
```
