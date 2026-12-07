[English](deploy.md) | [Bahasa Indonesia](deploy_ID.md)

# Self-Hosting Memora on a VPS & Connecting Remotely

Deploy Memora on any Linux VPS and connect from your laptop, phone, or AI coding agents (Antigravity, Claude Code, Cursor, Codex).

## 1. Security First: Always Set `MEMORA_API_KEY`

When exposing Memora on a public VPS, **always** set a strong `MEMORA_API_KEY` in `.env`. All REST endpoints (except `GET /health` and the Web Dashboard shell `GET /`) verify `Authorization: Bearer <MEMORA_API_KEY>` using constant-time comparison (`crypto.ct_eq`).

```bash
# Generate a strong token
openssl rand -hex 32
```

## 2. Option A: Systemd + Caddy HTTPS (Bare Metal Binary, < 500 KB)

```bash
# On your VPS
curl -fsSL https://memora.muaraai.com/install.sh | sh
sudo mv ~/.local/bin/memora /usr/local/bin/memora
sudo mkdir -p /opt/memora && sudo cp .env.example /opt/memora/.env
# Edit /opt/memora/.env (set MEMORA_LLM_API_KEY, MEMORA_API_KEY, MEMORA_DB_PATH=/opt/memora/memora.db)

sudo cp deploy/memora.service deploy/memora-mcp.service /etc/systemd/system/
sudo systemctl enable --now memora memora-mcp
```

Use [deploy/Caddyfile](../deploy/Caddyfile) with Caddy for automatic HTTPS (`https://your-domain.com/` for Dashboard + REST API, `https://your-domain.com/mcp` for Streamable HTTP MCP).

## 3. Option B: Docker Compose

```bash
cp .env.example .env
# Edit .env with your API keys and MEMORA_API_KEY
docker compose up -d --build
```

## 4. Connect from Your Laptop / AI Agents

- **Web Dashboard**: Open `https://your-domain.com/` in any browser and enter your `MEMORA_API_KEY` in the Bearer Token field.
- **Antigravity / Cursor / Claude Code (Remote MCP)**: See `plugins/memora/antigravity-mcp.json` (`memora-vps` entry).
- **REST API from any device**:

```bash
curl -s -X POST https://your-domain.com/search \
  -H "Authorization: Bearer $MEMORA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"project preferences","user_id":"alice"}'
```
