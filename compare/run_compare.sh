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
echo "=== 2. Cold-Start & Peak RSS Comparison ==="
python3 - <<'PY'
import subprocess, time, importlib.util, resource

t0 = time.perf_counter()
subprocess.run(["./memora", "version"], check=True, stdout=subprocess.DEVNULL)
memora_ms = (time.perf_counter() - t0) * 1000.0
print(f"Memora native CLI cold-start: {memora_ms:.2f} ms")

t_py = time.perf_counter()
subprocess.run(["python3", "-c", "import sqlite3, json, hashlib, math"], check=True, stdout=subprocess.DEVNULL)
py_base_ms = (time.perf_counter() - t_py) * 1000.0
print(f"Python3 stdlib (sqlite3+json) cold-start: {py_base_ms:.2f} ms")

if importlib.util.find_spec("mem0") is not None:
    t1 = time.perf_counter()
    subprocess.run(["python3", "-c", "import mem0"], check=True, stdout=subprocess.DEVNULL)
    py_ms = (time.perf_counter() - t1) * 1000.0
    print(f"Mem0 Python full import cold-start: {py_ms:.2f} ms")
else:
    print("Mem0 Python full package not installed in active python3 (using direct mem0/memory/storage.py SQLiteManager for workload).")
PY

echo ""
echo "=== 3. 500-Memory Workload: Memora Native vs Memora Interpreter vs Mem0 Python ==="
echo -n "Memora Native:      "
"$BENCH_BIN"
echo -n "Memora Interpreter: "
mora run compare/bench_memora.mr
echo -n "Mem0 Python:        "
python3 compare/bench_mem0.py

echo ""
echo "=== 4. Generate SVG Benchmark Chart ==="
python3 compare/generate_svg.py "$BENCH_BIN"
