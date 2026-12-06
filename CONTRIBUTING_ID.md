[English](CONTRIBUTING.md) | [Bahasa Indonesia](CONTRIBUTING_ID.md)

# Panduan Kontribusi Memora

## Kebijakan Kontribusi (Khusus Anggota Organisasi MuaraAI)

Kontribusi kode langsung dan Pull Request ke repositori `MuaraAI/memora` **hanya diperuntukkan bagi anggota resmi organisasi GitHub MuaraAI**.

- Kontributor eksternal tidak dapat membuka Pull Request langsung ke repositori ini (workflow otomatis akan menutup PR dari non-anggota).
- **Cara komunitas tetap dapat berkontribusi:**
  - **Buka GitHub Issue**: Laporkan bug, ajukan permintaan fitur, atau bagikan hasil benchmark melalui [Template Issue](.github/ISSUE_TEMPLATE/).
  - **Fork di bawah Apache-2.0**: Anda dipersilakan melakukan fork repositori ini sesuai ketentuan [Apache License 2.0](LICENSE) dan [NOTICE](NOTICE).

---

## Alur Pengembangan Tim Inti MuaraAI

Setiap perubahan oleh anggota MuaraAI wajib lulus seluruh pengecekan sebelum merge ke `main`:

```bash
# 1. Cek tipe dan bentuk tensor
mora check

# 2. Cek format kode kanonik
mora fmt src/*.mr src/*/*.mr tests/*.mr compare/*.mr --check

# 3. Jalankan unit & integration test
mora test

# 4. Kompilasi binary native (wajib bebas error E0501)
mora build --native -o memora

# 5. Jalankan uji E2E live REST & MCP
python3 compare/e2e_live_test.py
```

### Keamanan Secret
Jangan pernah melakukan commit berkas `.env`, API key, token, atau berkas `*.db`. Seluruh kredensial wajib dibaca dari variabel environment.
