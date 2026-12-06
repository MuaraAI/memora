# AGENT.md — Memora Engineering Guide

Engineering instructions for AI coding agents working in `MuaraAI/memora`.

## 1. Prerequisites & Toolchain Setup

Before editing or verifying `.mr` code, ensure the Mora toolchain (`>= 0.5.0`) and agent skills are installed:

```bash
# Install Mora compiler & runtime
curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
mora --version   # requires mora >= 0.5.0

# Install Mora & Memora agent skills
npx skills add MuaraAI/Mora
npx skills add MuaraAI/memora
```

Optional for benchmarks & live E2E tests:
- `python3` (stdlib only, no pip packages required)
- `gcc` or `clang` (used by `mora build --native`)

## 2. Repository Map & Import DAG

Strict acyclic import order (no circular imports, `E0204`):

```text
src/types.mr -> src/i18n.mr -> src/config.mr -> src/prompts.mr -> src/traits.mr
    -> src/store/sqlite_vector.mr, src/store/sqlite_history.mr,
       src/llm/openai_compat.mr, src/embedder/openai_compat.mr
    -> src/memory.mr
    -> src/server/rest.mr, src/mcp/server.mr
    -> src/main.mr
```

- `tests/`: `store_test.mr`, `memory_test.mr`, `rest_test.mr`, `i18n_test.mr`
- `compare/`: `bench_memora.mr`, `bench_mem0.py`, `run_compare.sh`, `e2e_live_test.py`
- `website/`: static HTML/CSS/JS landing page (`memora.muaraai.com`), governed by `DESIGN.md`

## 3. Hard Coding & Native-Parity Constraints

- **100% `--native` compatibility**: Do **not** use `llm.*`, `py.*`, or `try / catch` anywhere in `src/` — they fail `mora build --native` with `E0501`. Use `http.request_ex` + `json.*` + explicit prefix/key checks instead.
- **Mora syntax**: `{ }` blocks, no semicolons (`;`), no `async`/`await`, explicit types on empty collections (`var xs: list[str] = []`, `var m: map[str, str] = {}`), local imports must start with `./` or `../`, and `os.args()` starts at index `0` for the first user argument.
- **Bilingual (`en` / `id`)**: Any new user-facing CLI or REST message must be added to both `en` and `id` in `src/i18n.mr`.
- **UI & Website (`website/`)**: Read `DESIGN.md` for palette, typography, and dials before editing `website/`. Keep zero em dashes, WCAG AA contrast in Dark and Light modes, and matching `en`/`id` keys in `website/app.js`.
- **Secret Hygiene**: Never hardcode API keys or tokens. Read credentials solely from environment variables (`MEMORA_LLM_API_KEY`, `MEMORA_EMBED_API_KEY`, `MEMORA_API_KEY`).

## 4. Verification Commands (Required Before Completion)

```bash
mora check
mora fmt src/*.mr src/*/*.mr tests/*.mr compare/*.mr --check
mora test
mora build --native -o memora
python3 compare/e2e_live_test.py
```

## 5. Contribution Policy

Direct Pull Requests to `MuaraAI/memora` are restricted to **MuaraAI GitHub Organization members**. External contributors should open GitHub Issues or fork under Apache-2.0 (`LICENSE`, `NOTICE`).
