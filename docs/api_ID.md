[English](api.md) | [Bahasa Indonesia](api_ID.md)

# Referensi REST API Memora

Jalankan server:

```bash
./memora serve --addr 127.0.0.1:8000
```

## Autentikasi

Jika `MEMORA_API_KEY` diisi, seluruh endpoint selain `GET /health` wajib menyertakan header:

```text
Authorization: Bearer <MEMORA_API_KEY>
```

## Daftar Endpoint

| Method | Path | Deskripsi |
| --- | --- | --- |
| `GET` | `/health` | Cek status server (`{"status":"ok","service":"memora","version":"0.1.0"}`) |
| `POST` | `/memories` | Ekstrak & simpan memori (`messages`, `user_id`/`agent_id`/`run_id`, `metadata`, `infer`, `expiration_date`) |
| `GET` | `/memories` | Daftar memori per scope (`?user_id=...&agent_id=...&run_id=...&limit=100`) |
| `GET` | `/memories/{id}` | Ambil satu memori berdasarkan ID |
| `PUT` | `/memories/{id}` | Perbarui teks memori (`{"data": "..."}` atau `{"text": "..."}`) |
| `DELETE` | `/memories/{id}` | Hapus satu memori berdasarkan ID |
| `DELETE` | `/memories` | Hapus semua memori dalam scope (`?user_id=...`) |
| `GET` | `/memories/{id}/history` | Ambil jejak audit (`ADD`, `UPDATE`, `DELETE`) untuk sebuah memori |
| `POST` | `/search` | Pencarian semantik (`query`, `user_id`/`agent_id`/`run_id`, `filters`, `limit`, `threshold`) |
| `POST` | `/reset` | Hapus seluruh memori dan history |
| `GET` | `/configure` | Lihat konfigurasi aktif (API key disamarkan sebagai `***`) |
| `POST` | `/configure` | Ubah `lang` (`en` \| `id`) dan pengaturan LLM/Embedder secara runtime di SQLite |

## Contoh Penggunaan

```bash
# Tambah memori
curl -s -X POST http://127.0.0.1:8000/memories \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Saya suka nasi goreng"}],"user_id":"alice"}'

# Cari memori
curl -s -X POST http://127.0.0.1:8000/search \
  -H "Content-Type: application/json" \
  -d '{"query":"makanan favorit","user_id":"alice","limit":5}'

# Ubah bahasa respons API ke Bahasa Indonesia
curl -s -X POST http://127.0.0.1:8000/configure \
  -H "Content-Type: application/json" \
  -d '{"lang":"id"}'
```
