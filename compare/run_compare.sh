#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

BENCH_BIN="/tmp/bench_memora_native_$$"
trap 'rm -f "$BENCH_BIN"' EXIT

echo "=== 1. Build Memora Native Binary & Benchmark Binary ==="
mora build --native -o memora
mora build --native compare/bench_memora.mr -o "$BENCH_BIN"
mora size memora

echo ""
echo "=== 2. Full Head-to-Head Benchmark (RAM RSS, Cold-Start, Speed, Size, v0.2 Ops) ==="
python3 compare/generate_svg.py "$BENCH_BIN"
