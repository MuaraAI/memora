# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in **Memora**, please **do not** disclose it in a public GitHub Issue.

Report it privately via either:
- **GitHub Security Advisories**: `https://github.com/MuaraAI/memora/security/advisories/new`
- **Email**: `admin@muaraai.com`

Please include:
- A clear description of the vulnerability and potential impact
- Steps to reproduce or a minimal proof-of-concept
- Affected version (`memora --version`) and environment

## Secret Hygiene

- Never hardcode `MEMORA_LLM_API_KEY`, `MEMORA_EMBED_API_KEY`, or `MEMORA_API_KEY` in `.mr` files, `website/`, or commits.
- When running `memora serve` on a public network, always set `MEMORA_API_KEY` so endpoints require Bearer token authentication (`crypto.ct_eq`).
