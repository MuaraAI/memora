[English](hooks.md) | [Bahasa Indonesia](hooks_ID.md)

# Hook "Second Brain" Selalu Aktif (`v1.0.0`)

Lifecycle hook Memora berjalan otomatis selama sesi agen tanpa perlu agen memanggil tool MCP secara manual:

| Event Hook | Perintah Memora | Perilaku |
|---|---|---|
| `SessionStart` | `memora hook session-start` | Mengambil memori terbaru user ke `additionalContext` |
| `UserPromptSubmit` | `memora hook user-prompt` | Pencarian semantik terhadap prompt user untuk injeksi konteks relevan |
| `Stop` | `memora hook stop` | Mengekstrak & merekonsiliasi fakta dari percakapan terbaru |
| `PreCompact` / `SessionEnd` | `memora hook flush` | Menyimpan sisa konteks percakapan sebelum kompresi/selesai |

## Mode Lokal vs VPS Remote
- **Lokal**: Menyimpan langsung ke `MEMORA_DB_PATH` (`./memora.db`).
- **VPS Remote**: Atur `MEMORA_REMOTE_URL=https://memora.yourdomain.com` dan `MEMORA_API_KEY=...` agar semua hook diteruskan lewat HTTPS dengan Bearer auth.
