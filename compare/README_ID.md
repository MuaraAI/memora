[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Suite Perbandingan Memora vs Mem0

Suite ini mengadu **Memora (`v0.2.0`, 100% Mora `--native`)** melawan **Mem0 (referensi Python asli `SQLiteManager`)** pada ukuran distribusi, latensi cold-start, Peak RAM (RSS), throughput, serta seluruh beban kerja v0.1 + v0.2.

## Hasil Pengukuran Nyata (Linux x86_64, `mora 0.5.0`)

![Benchmark Memora vs Mem0](benchmark.svg)

Beban uji (654 operasi): 500 insert memori + 500 baris audit `history`, pencarian cosine top-10 (`8D`), pencarian berfilter (`$in:` + `$gt:`), rerank leksikal (top-30), 100 relasi graph + pencarian 1-hop, 50 update, dan hapus per scope. Peak RSS diukur per proses lewat `os.wait4`.

| Metrik | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Ukuran Distribusi** | **302.512 B (295 KB ELF64)** | Membutuhkan runtime `mora` | Python 3.14 + dependensi `mem0ai` |
| **Cold-Start CLI** | **3,82 ms** | — | 53,36 ms (stdlib `sqlite3+json` saja) |
| **Peak RAM (RSS)** | **14,03 MB** | 14,21 MB | 21,88 MB |
| **500 Insert + History** | **80 ms** | 66 ms | 236 ms |
| **Pencarian Cosine Top-10** | **3 ms** | 48 ms | 3 ms |
| **Pencarian Filter (`$in+$gt`)** | **2 ms** | 28 ms | 1 ms |
| **Lexical Rerank (Top-30)** | **3 ms** | 49 ms | 3 ms |
| **100 Operasi Graph + 1-Hop** | **4 ms** | 8 ms | 20 ms |
| **50 Update** | **1 ms** | 1 ms | 9 ms |
| **Hapus per Scope** | **1 ms** | 2 ms | 1 ms |
| **Total Beban Uji** | **94 ms** | 202 ms | 273 ms (~2,9x lebih lambat) |
| **Throughput** | **6.957 ops/dtk** | 3.238 ops/dtk | 2.396 ops/dtk |

## Cara Menjalankan

```bash
# 1. Jalankan perbandingan lengkap & regenerasi benchmark.svg
bash compare/run_compare.sh

# 2. Jalankan uji E2E live ke server REST & MCP stdio (mock OpenAI, nol biaya token)
python3 compare/e2e_live_test.py
```
