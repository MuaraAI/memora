#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${MEMORA_URL:-http://127.0.0.1:8000}"
AUTH_HEADER=""
if [ -n "${MEMORA_API_KEY:-}" ]; then
  AUTH_HEADER="-H \"Authorization: Bearer ${MEMORA_API_KEY}\""
fi

echo "== 1. Health =="
curl -fsS "${BASE_URL}/health" && echo ""

echo "== 2. Add memory (infer=false) =="
ADD_RES=$(curl -fsS -X POST "${BASE_URL}/memories" \
  -H "Content-Type: application/json" \
  ${AUTH_HEADER} \
  -d '{"messages":[{"role":"user","content":"I prefer Mora and TypeScript for backend services"}],"user_id":"alice","infer":false,"metadata":{"category":"tech"}}')
echo "$ADD_RES"

echo "== 3. Search =="
curl -fsS -X POST "${BASE_URL}/search" \
  -H "Content-Type: application/json" \
  ${AUTH_HEADER} \
  -d '{"query":"backend language preference","user_id":"alice","limit":5}' && echo ""

echo "== 4. List & Filter =="
curl -fsS "${BASE_URL}/memories?user_id=alice&category=tech&page=1&page_size=10" ${AUTH_HEADER} && echo ""

echo "== 5. Users & Summary =="
curl -fsS "${BASE_URL}/users" ${AUTH_HEADER} && echo ""
curl -fsS "${BASE_URL}/summary" ${AUTH_HEADER} && echo ""

echo "== 6. Export =="
curl -fsS -X POST "${BASE_URL}/exports" \
  -H "Content-Type: application/json" \
  ${AUTH_HEADER} \
  -d '{"user_id":"alice","format":"json"}' && echo ""

echo "== 7. OpenAPI =="
curl -fsS "${BASE_URL}/openapi.json" | head -c 200 && echo "..."
