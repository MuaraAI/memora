[English](CONTRIBUTING.md) | [Bahasa Indonesia](CONTRIBUTING_ID.md)

# Contributing to Memora

## Contribution Policy (MuaraAI Organization Members Only)

Direct code contributions and Pull Requests to `MuaraAI/memora` are restricted to **members of the MuaraAI GitHub Organization**.

- External community developers are **not** permitted to open Pull Requests directly against this repository (automated policy closes non-member PRs).
- **How you can participate:**
  - **Open a GitHub Issue**: Report bugs, request features, or share benchmark feedback using our [Issue Templates](.github/ISSUE_TEMPLATE/).
  - **Fork under Apache-2.0**: You are welcome to fork this repository under the terms of the [Apache License 2.0](LICENSE) and [NOTICE](NOTICE).

---

## MuaraAI Core Team Development Workflow

All changes by MuaraAI members must pass the full verification suite before merging to `main`:

```bash
# 1. Type and tensor-shape check
mora check

# 2. Canonical formatting check
mora fmt src/*.mr src/*/*.mr tests/*.mr compare/*.mr --check

# 3. Run unit & integration tests (TDD required for new features)
mora test

# 4. Compile native binary (must have zero E0501 errors)
mora build --native -o memora

# 5. Run live REST & MCP E2E tests
python3 compare/e2e_live_test.py
```

### Secret Hygiene
Never commit `.env`, API keys, tokens, or `*.db` files. Read secrets solely from environment variables.
