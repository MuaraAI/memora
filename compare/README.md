[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Memora vs Mem0 Comparison Suite

This suite benchmarks **Memora (`v1.0.0`, 100% Mora `--native`)** against **Mem0 (original Python reference `SQLiteManager`)** across distribution size, cold-start latency, Peak RAM (RSS), throughput, and full 654-op workloads.

## Measured Results (Linux x86_64, `v1.0.0`)

![Memora vs Mem0 Benchmark](benchmark.svg)

Workload (654 operations): 500 memory inserts + 500 `history` audit rows, top-10 cosine search (`8D`), filtered search (`$in:` + `$gt:`), lexical rerank (top-30), 100 graph relations + 1-hop search, 50 updates, and scope deletion. Peak RSS measured per process via `os.wait4`.

| Metric | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Distribution Size** | **509,504 B (498 KB ELF64)** | Requires `mora` runtime | Python `>=3.10` + `mem0ai` deps |
| **CLI Cold-Start** | **2.79 ms** | — | 56.64 ms (stdlib `sqlite3+json` only) |
| **Peak RAM (RSS)** | **14.02 MB** | 14.02 MB | 21.88 MB |
| **500 Inserts + History** | **87 ms** | 76 ms | 296 ms |
| **Top-10 Cosine Search** | **3 ms** | 54 ms | 4 ms |
| **Filtered Search (`$in+$gt`)** | **2 ms** | 33 ms | 2 ms |
| **Lexical Rerank (Top-30)** | **3 ms** | 51 ms | 3 ms |
| **100 Graph Ops + 1-Hop** | **6 ms** | 8 ms | 22 ms |
| **50 Updates** | **1 ms** | 2 ms | 11 ms |
| **Scope Delete** | **1 ms** | 2 ms | 1 ms |
| **Total Workload** | **103 ms** | 226 ms | 339 ms (~3.3x slower) |
| **Throughput** | **6,350 ops/sec** | 2,894 ops/sec | 1,929 ops/sec |

## Running the Suite

```bash
# 1. Run full head-to-head comparison & regenerate benchmark.svg
bash compare/run_compare.sh

# 2. Run live E2E test against native REST server & MCP stdio server (mock OpenAI, zero token cost)
python3 compare/e2e_live_test.py
```
