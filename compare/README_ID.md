[English](README.md) | [Bahasa Indonesia](README_ID.md)

# Suite Perbandingan Memora vs Mem0

Suite ini mengadu **Memora (`v1.2.0`, 100% Mora `--native`)** melawan **Mem0 (referensi Python asli `SQLiteManager` dan `v2.2.1` SDK + Qdrant)** pada ukuran distribusi, latensi cold-start, Peak RAM (RSS), throughput, beban kerja SQLite 654 operasi, Ollama lokal, serta mode offline tanpa internet.

## Ringkasan Keunggulan Terukur
- **Hemat Token LLM (~50% di turn awal)**: *Empty-Scope Fast-Path* melewati call LLM rekonsiliasi ke-2 saat scope masih kosong; *Dual-Model Routing* opsional menjaga model reasoning hanya dipakai saat ada konflik memori.
- **1x Request Embedder (`embed_batch`)**: Mengirim seluruh fakta hasil ekstraksi dalam 1 call `/v1/embeddings`.
- **Hemat Disk >3x (`q8:`)**: Kuantisasi int8 di SQLite menekan ukuran vektor (`4,0 KB` total DB untuk 50 dokumen 384-dim pada mode `local`).
- **18,8x–24,5x Lebih Ringan RAM & Startup**: RAM idle `4,43 MB` (vs `108,5 MB` Mem0 SDK), cold-start CLI `8,52 ms` (vs `140,31 ms` `python3`), dan `1,71 ms/dok` ingest offline.

## Hasil Terukur (Linux x86_64, `v1.2.0`)

![Benchmark Memora vs Mem0](benchmark.svg)

Beban kerja (654 operasi): 500 insert memori + 500 baris audit `history`, pencarian cosine top-10 (`8D`), pencarian berfilter (`$in:` + `$gt:`), rerank leksikal (top-30), 100 relasi graph + pencarian 1-hop, 50 update, dan hapus per scope. Peak RSS diukur per proses via `os.wait4`.

| Metrik | Memora Native (`--native`) | Memora Interpreter (`mora run`) | Mem0 Python (`SQLiteManager`) |
| --- | --- | --- | --- |
| **Ukuran Distribusi** | **557.040 B (544 KB ELF64)** | Membutuhkan runtime `mora` | Python `>=3.10` + dependensi `mem0ai` |
| **Cold-Start CLI** | **8,52 ms** | — | 140,31 ms (hanya stdlib `sqlite3+json`) |
| **Peak RAM (RSS)** | **13,90 MB** | 14,03 MB | 21,82 MB |
| **500 Insert + History** | 238 ms | **199 ms** | 232 ms |
| **Pencarian Cosine Top-10** | 5 ms | 104 ms | **4 ms** |
| **Pencarian Filter (`$in+$gt`)** | 6 ms | 45 ms | **1 ms** |
| **Rerank Leksikal (Top-30)** | 3 ms | 98 ms | **2 ms** |
| **100 Operasi Graph + 1-Hop** | 10 ms | **7 ms** | 19 ms |
| **50 Update** | **3 ms** | 5 ms | 10 ms |
| **Hapus per Scope** | 3 ms | 2 ms | **1 ms** |
| **Total Beban Kerja** | **268 ms** | 460 ms | 269 ms |
| **Throughput** | **2.440 ops/detik** | 1.422 ops/detik | 2.431 ops/detik |

## Benchmark Edge Tanpa Internet (`v1.2.0`, `MEMORA_EMBED_PROVIDER=local`)

![Benchmark Edge Tanpa Internet Memora v1.2.0](benchmark_offline_v12.svg)

Diukur pada `v1.2.0` lewat `python3 compare/bench_offline_local.py` (`384-dim` `q8:`, 0 HTTP/Ollama/Docker/Python), dibandingkan berdampingan dengan Mem0 `v2.2.1` (`631,8 ms` startup, `108,50 MB` idle, `111,09 MB` puncak):
- **Startup**: `33,25 ms` (**19,0x lebih cepat**) | **RAM Idle**: `4,43 MB` (**24,5x lebih hemat**) | **RAM Puncak**: `10,04 MB` (**11,1x lebih hemat**) | **DB (50 dok)**: `4,0 KB`
- **Ingest 50 dok (HTTP + local embed + `q8:` SQLite)**: **`85,54 ms` (`1,71 ms/dok`)**
- **Rata-rata Search (5 query pada 50 dok)**: **`2,86 ms`** (5/5 Top-1 akurat)

## Hasil Uji Ollama Lokal Head-to-Head (`v1.1.0`, 0 Internet Latency)

![Benchmark Ollama Lokal Memora vs Mem0 (v1.1.0)](benchmark_local.svg)

Diukur secara lokal pada **`v1.1.0`** menggunakan Ollama (`http://127.0.0.1:11434/v1`) dengan **`muara-arus-1:latest`** + **`all-minilm`** (`384` dim):

| Metrik | Memora (`v1.1.0` Native REST) | Mem0 (`v2.2.1` Python SDK + Qdrant) |
| --- | ---: | ---: |
| **Startup / Init Time** | **25,8 ms** | 631,8 ms (~24,5x lebih lambat) |
| **RAM Idle (`VmRSS`)** | **4,50 MB** | 108,50 MB (~24,1x lebih besar) |
| **RAM Puncak (`VmHWM`)** | **5,92 MB** | 111,09 MB (~18,8x lebih besar) |
| **Add 1 Conv (`infer=true`)** | **6.624,1 ms** *(0 retry)* | 32.428,4 ms (~4,9x lebih lambat) |
| **Fakta Terekstrak** | **6 fakta** | 2 fakta |
| **Rata-rata Search (6 query)** | **12,3 ms** | 17,1 ms (~1,4x lebih lambat) |
| **CRUD `update` (re-embed)** | **15,2 ms** | 23,4 ms |
| **CRUD `history` / `delete`** | **0,8 / 0,9 ms** *(HTTP)* | 1,3 / 1,1 ms *(in-process)* |
| **Ingest File 3 Chunk (`infer=false`)** | 468,1 ms | **420,3 ms** |

## Hasil Uji Real-API Head-to-Head (`v1.0.0`)

![Benchmark Real-API Memora vs Mem0 (v1.0.0)](benchmark_real_api.svg)

Diukur langsung pada **`v1.0.0`** menggunakan endpoint OpenAI-compatible dengan LLM **`gcli/grok-4.5-medium`** dan Embedder **`openrouter/openai/text-embedding-3-large`** (`3072` dim): percakapan bilingual EN+ID (`infer=true`), 3 chunk `README.md` (`infer=false`), 6 query semantic search (EN, ID, recall file, negatif), dan CRUD lengkap (`get_all`, `get`, `update`, `history`, `delete`).

| Metrik | Memora (`v1.0.0` Native REST) | Mem0 (`v2.2.1` Python SDK + Qdrant) |
| --- | ---: | ---: |
| **Startup / Init Time** | **27,5 ms** | 669,6 ms (~24,3x lebih lambat) |
| **RAM Idle (`VmRSS`)** | **4,49 MB** | 108,21 MB (~24,1x lebih besar) |
| **RAM Puncak (`VmHWM`)** | **20,82 MB** | 113,64 MB (~5,5x lebih besar) |
| **Ukuran Disk Storage** | 1.033,8 KB | **268,7 KB** |
| **Fakta Terekstrak (1 conv EN+ID)** | **6 fakta** | 5 fakta |
| **Ingest File 3 Chunk (`infer=false`)** | 2.930,7 ms | **2.286,1 ms** |
| **Rata-rata Search (6 query)** | 1.081,5 ms | **848,7 ms** |
| **CRUD `get_all` / `get` / `history` / `delete`** | 6,7 / 3,5 / 2,7 / 3,4 ms *(HTTP)* | **0,7 / 0,1 / 0,1 / 0,6 ms** *(in-process)* |
| **CRUD `update` (re-embed 3072-dim)** | 1.013,2 ms | **787,7 ms** |

> **Catatan jujur**: Memora berjalan lewat server HTTP REST (`memora serve`), sedangkan Mem0 berjalan in-process Python SDK (`Memory.from_config` dengan Qdrant lokal + `MEM0_TELEMETRY=false`). Memora tepat sasaran di Top-1 untuk query Bahasa Indonesia (`Switched production server deployment from PostgreSQL to single binary on Linux Ubuntu with SQLite WAL`), sementara Top-1 Mem0 masih mengambil profil umum. Kompresi BLOB vektor SQLite dan HTTP keep-alive connection pooling dijadwalkan di [`v1.1.0`](../docs/roadmap_ID.md).

## Menjalankan Suite

```bash
# 1. Jalankan perbandingan head-to-head lengkap & buat ulang benchmark.svg
bash compare/run_compare.sh

# 2. Jalankan pengujian E2E langsung ke server REST native & server MCP stdio (mock OpenAI, 0 biaya token)
python3 compare/e2e_live_test.py

# 3. Jalankan benchmark real-API head-to-head (100% lewat env var, tanpa hardcode key/URL)
BENCH_API_KEY="your-key" BENCH_BASE_URL="https://your-openai-compat-endpoint/v1" \
  BENCH_LLM_MODEL="gcli/grok-4.5-medium" BENCH_EMBED_MODEL="openrouter/openai/text-embedding-3-large" \
  BENCH_EMBED_DIMS="3072" MEM0_TELEMETRY="false" python3 compare/bench_real_api.py
```
