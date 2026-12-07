[English](edge-offline.md) | [Bahasa Indonesia](edge-offline_ID.md)

# Setup Edge Tanpa Internet (`MEMORA_EMBED_PROVIDER=local` & `gguf`)

Memora bisa berjalan **100% offline** dalam 1 binary native `~520 KB` dengan **0 akses internet, 0 Docker, 0 Python, dan 0 daemon Ollama**.

## Mode 1: Pure-Mora Tanpa Dependensi (`local`)

Cocok untuk perangkat edge, server air-gapped, dan memori CLI/MCP/Hook instan tanpa perlu mengunduh file model apa pun:

```bash
export MEMORA_EMBED_PROVIDER=local
export MEMORA_EMBED_DIMS=384
export MEMORA_ENABLE_RERANK=true
export MEMORA_DB_PATH=./memora_offline.db

# Jalankan REST server + Web Dashboard
./memora serve --addr 127.0.0.1:8000

# Atau simpan & cari langsung lewat CLI (pakai --no-infer jika tidak ada LLM aktif)
./memora add "Deploy single binary di Ubuntu dengan SQLite WAL" --user alice --no-infer
./memora search "deploy Ubuntu SQLite" --user alice
```

Pada mode `local`, Memora menghitung embedding kata, bigram, dan char-trigram L2-normalized langsung di dalam proses (`< 0.1 ms`), mengkuantisasi vektor dengan `q8:` di SQLite WAL, dan menggabungkannya dengan `HybridLexicalReranker` (`0.7 * vec + 0.3 * lex`).

## Mode 2: Neural GGUF Lokal via `llama.cpp` C FFI (`gguf`)

Jika sudah memiliki `libllama.so` / `libllama.dylib` / `llama.dll` (mis. dari `llama.cpp` atau `/usr/local/lib/ollama/libllama.so`) dan file model `.gguf` lokal (embedding dan/atau LLM):

```bash
export MEMORA_EMBED_PROVIDER=gguf
export MEMORA_GGUF_PATH=/path/to/all-minilm-l6-v2.gguf
export MEMORA_LLM_PROVIDER=gguf
export MEMORA_LLM_GGUF_PATH=/path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf
export MEMORA_LLAMA_LIB=/usr/local/lib/ollama/libllama.so
export MEMORA_EMBED_DIMS=384

./memora serve --addr 127.0.0.1:8000
```

Memora memuat `libllama.so` secara dinamis lewat `dlopen` (`src/native/gguf_llama_shim.c`), menyimpan cache model/konteks di memori, menjalankan `llama_decode`, dan menyimpan vektor `q8:` ke SQLite.

## Benchmark Offline

Jalankan benchmark offline 0-HTTP secara lokal:

```bash
python3 compare/bench_offline_local.py
```
