[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Suite Perbandingan Memora vs Mem0

Sebelum merilis **Memora v1.0**, suite ini melakukan benchmark dan verifikasi **Memora (100% Mora `--native`)** dibandingkan **Mem0 (referensi Python asli)** pada ukuran distribusi, latensi cold-start, throughput SQLite + pencarian vektor lokal, serta paritas REST/MCP.

## Hasil Pengukuran Nyata (Linux x86_64, `mora 0.5.0`)

![Benchmark Memora vs Mem0](benchmark.svg)

Beban uji: 500 insert memori + 500 baris audit `history`, pencarian cosine similarity top-10 (vektor `8D`), 50 update, dan hapus berdasarkan scope (`compare/bench_memora.mr` vs `compare/bench_mem0.py` menggunakan `SQLiteManager` dari `mem0/memory/storage.py`).

| Metrik | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Ukuran Distribusi** | **264.160 B (~258 KB ELF64)** | Membutuhkan runtime `mora` | Python 3.14 + dependensi `mem0ai` |
| **Cold-Start CLI** | **2,90 ms** | — | 52,15 ms (stdlib `sqlite3+json` saja) |
| **500 Insert + History** | **85 ms** | 68 ms | 296 ms |
| **Pencarian Cosine Top-10** | **2 ms** | 46 ms | 4 ms |
| **50 Update** | **1 ms** | 2 ms | 10 ms |
| **Hapus per Scope** | **1 ms** | 1 ms | 1 ms |
| **Total Beban Uji** | **89 ms** | 117 ms | 311 ms (~3,5x lebih lambat) |

## Cara Menjalankan

```bash
# 1. Jalankan perbandingan lengkap (kompilasi native, ukur cold-start & beban 500 item)
bash compare/run_compare.sh

# 2. Jalankan uji E2E live ke server REST & MCP stdio (mock OpenAI, nol biaya token)
python3 compare/e2e_live_test.py
```

## Syarat Rilis v1.0

- `mora test` lulus 100% (unit, store, engine, REST, i18n).
- `mora build --native -o memora` terkompilasi bersih tanpa error `E0501`.
- `python3 compare/e2e_live_test.py` lulus seluruh pengujian live REST & MCP.
- Cold-start CLI di bawah 20 ms pada Linux x86_64 lokal.
