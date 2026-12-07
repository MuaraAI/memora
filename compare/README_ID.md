[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Suite Perbandingan Memora vs Mem0

Suite ini mengadu **Memora (`v1.0.0`, 100% Mora `--native`)** melawan **Mem0 (referensi Python asli `SQLiteManager`)** pada ukuran distribusi, latensi cold-start, Peak RAM (RSS), throughput, serta seluruh beban kerja 654 operasi.

## Hasil Terukur (Linux x86_64, `v1.0.0`)

![Benchmark Memora vs Mem0](benchmark.svg)

Beban kerja (654 operasi): 500 insert memori + 500 baris audit `history`, pencarian cosine top-10 (`8D`), pencarian berfilter (`$in:` + `$gt:`), rerank leksikal (top-30), 100 relasi graph + pencarian 1-hop, 50 update, dan hapus per scope. Peak RSS diukur per proses via `os.wait4`.

| Metrik | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Ukuran Distribusi** | **509.504 B (498 KB ELF64)** | Membutuhkan runtime `mora` | Python `>=3.10` + dependensi `mem0ai` |
| **Cold-Start CLI** | **2,79 ms** | — | 56,64 ms (hanya stdlib `sqlite3+json`) |
| **Peak RAM (RSS)** | **14,02 MB** | 14,02 MB | 21,88 MB |
| **500 Insert + History** | **87 ms** | 76 ms | 296 ms |
| **Pencarian Cosine Top-10** | **3 ms** | 54 ms | 4 ms |
| **Pencarian Filter (`$in+$gt`)** | **2 ms** | 33 ms | 2 ms |
| **Rerank Leksikal (Top-30)** | **3 ms** | 51 ms | 3 ms |
| **100 Operasi Graph + 1-Hop** | **6 ms** | 8 ms | 22 ms |
| **50 Update** | **1 ms** | 2 ms | 11 ms |
| **Hapus per Scope** | **1 ms** | 2 ms | 1 ms |
| **Total Beban Kerja** | **103 ms** | 226 ms | 339 ms (~3,3x lebih lambat) |
| **Throughput** | **6.350 ops/detik** | 2.894 ops/detik | 1.929 ops/detik |

## Menjalankan Suite

```bash
# 1. Jalankan perbandingan head-to-head lengkap & buat ulang benchmark.svg
bash compare/run_compare.sh

# 2. Jalankan pengujian E2E langsung ke server REST native & server MCP stdio (mock OpenAI, 0 biaya token)
python3 compare/e2e_live_test.py
```
