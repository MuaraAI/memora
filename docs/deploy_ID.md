[English](deploy.md) | [Bahasa Indonesia](deploy_ID.md)

# Deploy Memora di VPS & Akses dari Perangkat Lain

Deploy Memora di VPS Linux mana saja dan akses dari laptop, HP, atau AI coding agent (Antigravity, Claude Code, Cursor, Codex).

## 1. Keamanan Wajib: Isi `MEMORA_API_KEY`

Saat mengekspos Memora ke internet, **wajib** isi `MEMORA_API_KEY` yang kuat di `.env`. Seluruh endpoint REST (selain `GET /health` dan shell Web Dashboard `GET /`) memverifikasi header `Authorization: Bearer <MEMORA_API_KEY>` dengan perbandingan waktu konstan (`crypto.ct_eq`).

```bash
# Buat token acak yang kuat
openssl rand -hex 32
```

## 2. Opsi A: Systemd + Caddy HTTPS (Binary Native < 500 KB)

```bash
# Di VPS Anda
curl -fsSL https://memora.muaraai.com/install.sh | sh
sudo mv ~/.local/bin/memora /usr/local/bin/memora
sudo mkdir -p /opt/memora && sudo cp .env.example /opt/memora/.env
# Edit /opt/memora/.env (isi MEMORA_LLM_API_KEY, MEMORA_API_KEY, MEMORA_DB_PATH=/opt/memora/memora.db)

sudo cp deploy/memora.service deploy/memora-mcp.service /etc/systemd/system/
sudo systemctl enable --now memora memora-mcp
```

Gunakan [deploy/Caddyfile](../deploy/Caddyfile) bersama Caddy untuk HTTPS otomatis (`https://domain-anda.com/` untuk Dashboard + REST API, `https://domain-anda.com/mcp` untuk Streamable HTTP MCP).

## 3. Opsi B: Docker Compose

```bash
cp .env.example .env
# Edit .env dengan API key LLM dan MEMORA_API_KEY
docker compose up -d --build
```

## 4. Konek dari Laptop / AI Agent

- **Web Dashboard**: Buka `https://domain-anda.com/` di browser lalu masukkan `MEMORA_API_KEY` di kolom Bearer Token.
- **Antigravity / Cursor / Claude Code (Remote MCP)**: Lihat `plugins/memora/antigravity-mcp.json` (bagian `memora-vps`).
- **REST API dari perangkat mana saja**:

```bash
curl -s -X POST https://domain-anda.com/search \
  -H "Authorization: Bearer $MEMORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"preferensi proyek","user_id":"alice"}'
```
