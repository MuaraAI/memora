[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Memora vs Mem0 Comparison Suite

This suite benchmarks **Memora (`v0.2.0`, 100% Mora `--native`)** against **Mem0 (original Python reference `SQLiteManager`)** across distribution size, cold-start latency, Peak RAM (RSS), throughput, and full v0.1 + v0.2 workloads.

## Measured Results (Linux x86_64, `mora 0.5.0`)

![Memora vs Mem0 Benchmark](benchmark.svg)

Workload (654 operations): 500 memory inserts + 500 `history` audit rows, top-10 cosine search (`8D`), filtered search (`$in:` + `$gt:`), lexical rerank (top-30), 100 graph relations + 1-hop search, 50 updates, and scope deletion. Peak RSS measured per process via `os.wait4`.

| Metric | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Distribution Size** | **302,512 B (295 KB ELF64)** | Requires `mora` runtime | Python 3.14 + `mem0ai` deps |
| **CLI Cold-Start** | **3.82 ms** | — | 53.36 ms (stdlib `sqlite3+json` only) |
| **Peak RAM (RSS)** | **14.03 MB** | 14.21 MB | 21.88 MB |
| **500 Inserts + History** | **80 ms** | 66 ms | 236 ms |
| **Top-10 Cosine Search** | **3 ms** | 48 ms | 3 ms |
| **Filtered Search (`$in+$gt`)** | **2 ms** | 28 ms | 1 ms |
| **Lexical Rerank (Top-30)** | **3 ms** | 49 ms | 3 ms |
| **100 Graph Ops + 1-Hop** | **4 ms** | 8 ms | 20 ms |
| **50 Updates** | **1 ms** | 1 ms | 9 ms |
| **Scope Delete** | **1 ms** | 2 ms | 1 ms |
| **Total Workload** | **94 ms** | 202 ms | 273 ms (~2.9x slower) |
| **Throughput** | **6,957 ops/sec** | 3,238 ops/sec | 2,396 ops/sec |

## Running the Suite

```bash
# 1. Run full head-to-head comparison & regenerate benchmark.svg
bash compare/run_compare.sh

# 2. Run live E2E test against native REST server & MCP stdio server (mock OpenAI, zero token cost)
python3 compare/e2e_live_test.py
```
