# Remote VPS Always-On Second Brain Hooks

Run Memora on your VPS (`memora serve --addr 0.0.0.0:8000` behind Caddy/HTTPS) and point your laptop's AI coding agents (Claude Code, Cursor, Antigravity, Codex) to it.

## 1. On the VPS
```bash
export MEMORA_API_KEY="your-strong-secret-key"
export MEMORA_LLM_API_KEY="sk-..."
memora serve --addr 127.0.0.1:8000
```

## 2. On Your Laptop
Set the environment variables from `.env.remote.example`:
```bash
export MEMORA_REMOTE_URL="https://memora.yourdomain.com"
export MEMORA_API_KEY="your-strong-secret-key"
export MEMORA_USER_ID="alice"
```
Every `memora hook session-start`, `memora hook user-prompt`, and `memora hook stop` will now automatically authenticate with `Bearer $MEMORA_API_KEY` and sync to your VPS!
