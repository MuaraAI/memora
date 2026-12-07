#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${MEMORA_URL:-http://127.0.0.1:8000}"

echo "== Store user-scoped preference =="
curl -fsS -X POST "${BASE_URL}/memories" -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Always format SQL in uppercase"}],"user_id":"alice","infer":false}' && echo ""

echo "== Store agent-scoped procedural memory =="
curl -fsS -X POST "${BASE_URL}/memories" -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"assistant","content":"Step 1: Run mora check. Step 2: Run mora test."}],"agent_id":"release-bot","infer":false,"metadata":{"memory_type":"procedural_memory"}}' && echo ""

echo "== Store run-scoped scratch memory =="
curl -fsS -X POST "${BASE_URL}/memories" -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"PR #42 passed Linux and macOS builds"}],"run_id":"ci-run-42","infer":false}' && echo ""

echo "== List all distinct entities =="
curl -fsS "${BASE_URL}/users" && echo ""
