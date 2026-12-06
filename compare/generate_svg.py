#!/usr/bin/env python3
"""Generate compare/benchmark.svg from real measured Memora vs Mem0 benchmark data."""

import json
import os
import subprocess
import sys
import time
import xml.etree.ElementTree as ET


def measure_cold_start(cmd):
    samples = []
    for _ in range(3):
        t0 = time.perf_counter()
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        samples.append((time.perf_counter() - t0) * 1000.0)
    return round(min(samples), 2)


def run_json_cmd(cmd):
    out = subprocess.check_output(cmd, text=True).strip()
    return json.loads(out)


def bar_width(val, max_val, max_px=340):
    if max_val <= 0:
        return 4
    w = (val / max_val) * max_px
    return max(4, round(w, 1))


def build_svg(data: dict) -> str:
    nat = data["memora_native"]
    interp = data["memora_interpreter"]
    py = data["mem0_python"]

    nat_total = nat["insert_ms"] + nat["search_ms"] + nat["update_ms"] + nat["delete_ms"]
    interp_total = interp["insert_ms"] + interp["search_ms"] + interp["update_ms"] + interp["delete_ms"]
    py_total = py["insert_ms"] + py["search_ms"] + py["update_ms"] + py["delete_ms"]

    cold_nat = data["cold_native_ms"]
    cold_py = data["cold_py_ms"]
    max_cold = max(cold_nat, cold_py, 1.0)
    max_total = max(nat_total, interp_total, py_total, 1)

    ops = [
        ("500 Inserts + History", nat["insert_ms"], interp["insert_ms"], py["insert_ms"]),
        ("Top-10 Cosine Search", nat["search_ms"], interp["search_ms"], py["search_ms"]),
        ("50 Updates", nat["update_ms"], interp["update_ms"], py["update_ms"]),
        ("Scope Delete", nat["delete_ms"], interp["delete_ms"], py["delete_ms"]),
    ]

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 520" width="920" height="520" role="img" aria-labelledby="bench-title bench-desc">',
        '  <title id="bench-title">Memora Native vs Mem0 Python Benchmark</title>',
        '  <desc id="bench-desc">Measured cold-start, total 500-memory workload, and per-operation latency comparison.</desc>',
        '  <defs>',
        '    <style>',
        '      .bg { fill: #0F1115; }',
        '      .card { fill: #171A20; stroke: #2C323D; stroke-width: 1; }',
        '      .title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 18px; font-weight: 700; }',
        '      .subtitle { fill: #A3A8B2; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }',
        '      .panel-title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 13px; font-weight: 600; }',
        '      .label { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }',
        '      .muted { fill: #A3A8B2; font-family: ui-monospace, monospace; font-size: 11px; }',
        '      .val { fill: #F0EEE9; font-family: ui-monospace, monospace; font-size: 11px; font-weight: 600; }',
        '      .accent { fill: #2DC49A; }',
        '      .mid { fill: #748094; }',
        '      .base { fill: #4A5260; }',
        '      .track { fill: #1E232B; }',
        '    </style>',
        '  </defs>',
        '  <rect class="bg" x="0" y="0" width="920" height="520" rx="12"/>',
        '  <text class="title" x="28" y="38">Memora (Mora Native) vs Mem0 (Python SQLiteManager)</text>',
        f'  <text class="subtitle" x="28" y="58">Measured on Linux x86_64 | Binary: {data["binary_kb"]} KB ELF64 | Workload: 500 memories + history + top-10 cosine search + 50 updates + delete (lower is faster)</text>',
        '',
        '  <!-- Legend -->',
        '  <rect class="accent" x="28" y="74" width="12" height="12" rx="2"/>',
        '  <text class="label" x="46" y="84">Memora Native (--native)</text>',
        '  <rect class="mid" x="220" y="74" width="12" height="12" rx="2"/>',
        '  <text class="label" x="238" y="84">Memora Interpreter (mora run)</text>',
        '  <rect class="base" x="450" y="74" width="12" height="12" rx="2"/>',
        '  <text class="label" x="468" y="84">Mem0 Python (SQLiteManager)</text>',
        '',
        '  <!-- Panel 1: Cold-Start -->',
        '  <rect class="card" x="28" y="102" width="420" height="145" rx="8"/>',
        '  <text class="panel-title" x="46" y="128">1. CLI Cold-Start Latency (ms)</text>',
        '  <text class="label" x="46" y="160">Memora Native</text>',
        '  <rect class="track" x="46" y="168" width="320" height="14" rx="3"/>',
        f'  <rect class="accent" x="46" y="168" width="{bar_width(cold_nat, max_cold, 320)}" height="14" rx="3"/>',
        f'  <text class="val" x="374" y="179">{cold_nat:.2f} ms</text>',
        '  <text class="label" x="46" y="206">Python3 stdlib (sqlite3+json)</text>',
        '  <rect class="track" x="46" y="214" width="320" height="14" rx="3"/>',
        f'  <rect class="base" x="46" y="214" width="{bar_width(cold_py, max_cold, 320)}" height="14" rx="3"/>',
        f'  <text class="val" x="374" y="225">{cold_py:.2f} ms</text>',
        '',
        '  <!-- Panel 2: Total Workload -->',
        '  <rect class="card" x="472" y="102" width="420" height="145" rx="8"/>',
        '  <text class="panel-title" x="490" y="128">2. Total 500-Memory Workload (ms)</text>',
        '  <text class="label" x="490" y="156">Memora Native</text>',
        '  <rect class="track" x="625" y="145" width="200" height="13" rx="3"/>',
        f'  <rect class="accent" x="625" y="145" width="{bar_width(nat_total, max_total, 200)}" height="13" rx="3"/>',
        f'  <text class="val" x="833" y="156">{nat_total} ms</text>',
        '  <text class="label" x="490" y="186">Memora Interpreter</text>',
        '  <rect class="track" x="625" y="175" width="200" height="13" rx="3"/>',
        f'  <rect class="mid" x="625" y="175" width="{bar_width(interp_total, max_total, 200)}" height="13" rx="3"/>',
        f'  <text class="val" x="833" y="186">{interp_total} ms</text>',
        '  <text class="label" x="490" y="216">Mem0 Python</text>',
        '  <rect class="track" x="625" y="205" width="200" height="13" rx="3"/>',
        f'  <rect class="base" x="625" y="205" width="{bar_width(py_total, max_total, 200)}" height="13" rx="3"/>',
        f'  <text class="val" x="833" y="216">{py_total} ms</text>',
        '',
        '  <!-- Panel 3: Operation Breakdown -->',
        '  <rect class="card" x="28" y="264" width="864" height="232" rx="8"/>',
        '  <text class="panel-title" x="46" y="290">3. Operation Breakdown (ms, lower is faster)</text>',
    ]

    y = 320
    for op_name, v_nat, v_int, v_py in ops:
        op_max = max(v_nat, v_int, v_py, 1)
        lines.append(f'  <text class="label" x="46" y="{y}">{op_name}</text>')
        # Three mini bars side by side in columns for clean comparison
        bx = 225
        bw = 160
        # Native
        lines.append(f'  <rect class="track" x="{bx}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="accent" x="{bx}" y="{y - 10}" width="{bar_width(v_nat, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{bx + bw + 6}" y="{y}">{v_nat} ms</text>')
        # Interpreter
        ix = 445
        lines.append(f'  <rect class="track" x="{ix}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="mid" x="{ix}" y="{y - 10}" width="{bar_width(v_int, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{ix + bw + 6}" y="{y}">{v_int} ms</text>')
        # Mem0 Python
        px = 665
        lines.append(f'  <rect class="track" x="{px}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="base" x="{px}" y="{y - 10}" width="{bar_width(v_py, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{px + bw + 6}" y="{y}">{v_py} ms</text>')
        y += 42

    lines.append('  <text class="muted" x="46" y="484">Generated by compare/generate_svg.py via compare/run_compare.sh</text>')
    lines.append('</svg>')
    return "\n".join(lines) + "\n"


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    memora_bin = os.path.join(root, "memora")
    bench_bin = sys.argv[1] if len(sys.argv) > 1 else "/tmp/bench_memora_native"

    if not os.path.exists(memora_bin):
        subprocess.run(["mora", "build", "--native", "-o", memora_bin], cwd=root, check=True)
    if not os.path.exists(bench_bin):
        subprocess.run(["mora", "build", "--native", "compare/bench_memora.mr", "-o", bench_bin], cwd=root, check=True)

    binary_kb = round(os.path.getsize(memora_bin) / 1024)
    cold_native_ms = measure_cold_start([memora_bin, "version"])
    cold_py_ms = measure_cold_start(["python3", "-c", "import sqlite3, json, hashlib, math"])

    memora_native = run_json_cmd([bench_bin])
    memora_interpreter = run_json_cmd(["mora", "run", "compare/bench_memora.mr"])
    mem0_python = run_json_cmd(["python3", "compare/bench_mem0.py"])

    payload = {
        "binary_kb": binary_kb,
        "cold_native_ms": cold_native_ms,
        "cold_py_ms": cold_py_ms,
        "memora_native": memora_native,
        "memora_interpreter": memora_interpreter,
        "mem0_python": mem0_python,
    }

    svg_path = os.path.join(root, "compare", "benchmark.svg")
    svg_text = build_svg(payload)
    ET.fromstring(svg_text)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_text)
    print(f"Wrote {svg_path}")


if __name__ == "__main__":
    main()
