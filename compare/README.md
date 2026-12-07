[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Memora vs Mem0 Comparison Suite

This suite benchmarks **Memora (`v1.2.0`, 100% Mora `--native`)** against **Mem0 (original Python reference `SQLiteManager` and `v2.2.1` SDK + Qdrant)** across distribution size, cold-start latency, Peak RAM (RSS), throughput, 654-op SQLite workloads, local Ollama, and zero-internet offline mode.

## Key Measured Savings (Why Memora Wins)
- **~50% Fewer LLM Tokens on Initial Turns**: Empty-Scope Fast-Path skips the redundant 2nd reconciliation LLM call when a scope is empty; optional `MEMORA_DECISION_LLM_*` reserves heavy reasoning models strictly for conflict resolution.
- **1x Batch Embedding Request**: `embed_batch` packs all extracted facts into a single `/v1/embeddings` call instead of N sequential HTTP round-trips.
- **>3x Smaller Disk Vectors (`q8:`)**: SQLite `q8:` int8 quantization shrinks stored embeddings (`4.0 KB` total DB for 50 384-dim docs in `local` mode).
- **18.8x–24.5x Lighter RAM & Startup**: `4.43 MB` idle RSS (vs `108.5 MB` Mem0 SDK), `8.52 ms` CLI cold-start (vs `140.31 ms` `python3`), and `1.71 ms/doc` offline ingest.

## Measured Results (Linux x86_64, `v1.2.0`)

![Memora vs Mem0 Benchmark](benchmark.svg)

Workload (654 operations): 500 memory inserts + 500 `history` audit rows, top-10 cosine search (`8D`), filtered search (`$in:` + `$gt:`), lexical rerank (top-30), 100 graph relations + 1-hop search, 50 updates, and scope deletion. Peak RSS measured per process via `os.wait4`.

| Metric | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Distribution Size** | **557,040 B (544 KB ELF64)** | Requires `mora` runtime | Python `>=3.10` + `mem0ai` deps |
| **CLI Cold-Start** | **8.52 ms** | — | 140.31 ms (stdlib `sqlite3+json` only) |
| **Peak RAM (RSS)** | **13.90 MB** | 14.03 MB | 21.82 MB |
| **500 Inserts + History** | 238 ms | **199 ms** | 232 ms |
| **Top-10 Cosine Search** | 5 ms | 104 ms | **4 ms** |
| **Filtered Search (`$in+$gt`)** | 6 ms | 45 ms | **1 ms** |
| **Lexical Rerank (Top-30)** | 3 ms | 98 ms | **2 ms** |
| **100 Graph Ops + 1-Hop** | 10 ms | **7 ms** | 19 ms |
| **50 Updates** | **3 ms** | 5 ms | 10 ms |
| **Scope Delete** | 3 ms | 2 ms | **1 ms** |
| **Total Workload** | **268 ms** | 460 ms | 269 ms |
| **Throughput** | **2,440 ops/sec** | 1,422 ops/sec | 2,431 ops/sec |

## Zero-Internet Edge Benchmark (`v1.2.0`, `MEMORA_EMBED_PROVIDER=local`)

![Memora v1.2.0 Zero-Internet Edge Benchmark](benchmark_offline_v12.svg)

Measured on `v1.2.0` via `python3 compare/bench_offline_local.py` (`384-dim` `q8:`, 0 HTTP/Ollama/Docker/Python), compared side-by-side against Mem0 `v2.2.1` (`631.8 ms` startup, `108.50 MB` idle, `111.09 MB` peak):
- **Startup**: `33.25 ms` (**19.0x faster**) | **Idle RAM**: `4.43 MB` (**24.5x smaller**) | **Peak RAM**: `10.04 MB` (**11.1x smaller**) | **DB (50 docs)**: `4.0 KB`
- **Ingest 50 docs (HTTP + local embed + `q8:` SQLite)**: **`85.54 ms` (`1.71 ms/doc`)**
- **Search Avg (5 queries across 50 docs)**: **`2.86 ms`** (5/5 Top-1 accurate)

## Local Ollama Head-to-Head Results (`v1.1.0`, Zero Internet Latency)

![Memora vs Mem0 Local Ollama Benchmark (v1.1.0)](benchmark_local.svg)

Measured locally on `v1.1.0` against Ollama (`http://127.0.0.1:11434/v1`) using **`muara-arus-1:latest`** + **`all-minilm`** (`384` dims):

| Metric | Memora (`v1.1.0` Native REST) | Mem0 (`v2.2.1` Python SDK + Qdrant) |
| --- | ---: | ---: |
| **Startup / Init Time** | **25.8 ms** | 631.8 ms (~24.5x slower) |
| **Idle RAM (`VmRSS`)** | **4.50 MB** | 108.50 MB (~24.1x larger) |
| **Peak RAM (`VmHWM`)** | **5.92 MB** | 111.09 MB (~18.8x larger) |
| **Add 1 Rich Conv (`infer=true`)** | **6,624.1 ms** *(0 retries)* | 32,428.4 ms (~4.9x slower) |
| **Extracted Facts** | **6 facts** | 2 facts |
| **Semantic Search Avg (6 queries)** | **12.3 ms** | 17.1 ms (~1.4x slower) |
| **CRUD `update` (re-embed)** | **15.2 ms** | 23.4 ms |
| **CRUD `history` / `delete`** | **0.8 / 0.9 ms** *(HTTP)* | 1.3 / 1.1 ms *(in-process)* |
| **File Ingest 3 Chunks (`infer=false`)** | 468.1 ms | **420.3 ms** |

## Real-API Head-to-Head Results (`v1.0.0`)

![Memora vs Mem0 Real-API Benchmark (v1.0.0)](benchmark_real_api.svg)

Measured live on `v1.0.0` against an OpenAI-compatible endpoint using LLM **`gcli/grok-4.5-medium`** and Embedder **`openrouter/openai/text-embedding-3-large`** (`3072` dims): bilingual EN+ID conversation (`infer=true`), 3 `README.md` chunks (`infer=false`), 6 semantic search queries (EN, ID, file recall, negative), and full CRUD (`get_all`, `get`, `update`, `history`, `delete`).

| Metric | Memora (`v1.0.0` Native REST) | Mem0 (`v2.2.1` Python SDK + Qdrant) |
| --- | ---: | ---: |
| **Startup / Init Time** | **27.5 ms** | 669.6 ms (~24.3x slower) |
| **Idle RAM (`VmRSS`)** | **4.49 MB** | 108.21 MB (~24.1x larger) |
| **Peak RAM (`VmHWM`)** | **20.82 MB** | 113.64 MB (~5.5x larger) |
| **Storage Disk Footprint** | 1,033.8 KB | **268.7 KB** |
| **Extracted Facts (1 rich EN+ID conv)** | **6 facts** | 5 facts |
| **File Ingest 3 Chunks (`infer=false`)** | 2,930.7 ms | **2,286.1 ms** |
| **Semantic Search Avg (6 queries)** | 1,081.5 ms | **848.7 ms** |
| **CRUD `get_all` / `get` / `history` / `delete`** | 6.7 / 3.5 / 2.7 / 3.4 ms *(HTTP)* | **0.7 / 0.1 / 0.1 / 0.6 ms** *(in-process)* |
| **CRUD `update` (re-embed 3072-dim)** | 1,013.2 ms | **787.7 ms** |

> **Honest notes**: Memora ran over HTTP REST (`memora serve`), while Mem0 ran in-process Python SDK (`Memory.from_config` with local Qdrant + `MEM0_TELEMETRY=false`). Memora hit Top-1 accurately on the Indonesian deployment query (`Switched production server deployment from PostgreSQL to single binary on Linux Ubuntu with SQLite WAL`), whereas Mem0's Top-1 returned the general profile fact. Compact SQLite vector BLOB storage and HTTP keep-alive connection pooling are planned for [`v1.1.0`](../docs/roadmap.md).

## Running the Suite

```bash
# 1. Run full head-to-head comparison & regenerate benchmark.svg
bash compare/run_compare.sh

# 2. Run live E2E test against native REST server & MCP stdio server (mock OpenAI, zero token cost)
python3 compare/e2e_live_test.py

# 3. Run real-API head-to-head benchmark (env-driven, zero hardcoded keys/URLs)
BENCH_API_KEY="your-key" BENCH_BASE_URL="https://your-openai-compat-endpoint/v1" \
  BENCH_LLM_MODEL="gcli/grok-4.5-medium" BENCH_EMBED_MODEL="openrouter/openai/text-embedding-3-large" \
  BENCH_EMBED_DIMS="3072" MEM0_TELEMETRY="false" python3 compare/bench_real_api.py
```
