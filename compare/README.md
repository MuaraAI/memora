[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Memora vs Mem0 Comparison Suite

Before releasing **Memora v1.0**, this suite benchmarks and verifies **Memora (100% Mora `--native`)** against **Mem0 (original Python reference)** across distribution size, cold-start latency, local SQLite + vector search throughput, and REST/MCP parity.

## Measured Results (Linux x86_64, `mora 0.5.0`)

![Memora vs Mem0 Benchmark](benchmark.svg)

Workload: 500 memory inserts + 500 `history` audit rows, top-10 cosine similarity search (`8D` vector), 50 updates, and scope deletion (`compare/bench_memora.mr` vs `compare/bench_mem0.py` using `mem0/memory/storage.py` `SQLiteManager`).

| Metric | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Distribution Size** | **264,160 B (~258 KB ELF64)** | Requires `mora` runtime | Python 3.14 + `mem0ai` deps |
| **CLI Cold-Start** | **2.90 ms** | — | 52.15 ms (stdlib `sqlite3+json` only) |
| **500 Inserts + History** | **85 ms** | 68 ms | 296 ms |
| **Top-10 Cosine Search** | **2 ms** | 46 ms | 4 ms |
| **50 Updates** | **1 ms** | 2 ms | 10 ms |
| **Scope Delete** | **1 ms** | 1 ms | 1 ms |
| **Total Workload** | **89 ms** | 117 ms | 311 ms (~3.5x slower) |

## Running the Suite

```bash
# 1. Run full head-to-head comparison (builds native, measures cold-start & 500-item workload)
bash compare/run_compare.sh

# 2. Run live E2E test against native REST server & MCP stdio server (mock OpenAI, zero token cost)
python3 compare/e2e_live_test.py
```

## v1.0 Release Gate

- `mora test` passes 100% (unit, store, engine, REST, i18n).
- `mora build --native -o memora` compiles cleanly with zero `E0501` errors.
- `python3 compare/e2e_live_test.py` passes all live REST & MCP assertions.
- Cold-start CLI under 20 ms on local Linux x86_64.
