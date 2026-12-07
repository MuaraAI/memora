#!/usr/bin/env python3
"""Generate compare/benchmark.svg from real measured Memora vs Mem0 benchmark data (RAM, Speed, Size, Ops)."""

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


def run_with_rss(cmd):
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    _, status, rusage = os.wait4(proc.pid, 0)
    stdout_data = proc.stdout.read() if proc.stdout else ""
    stderr_data = proc.stderr.read() if proc.stderr else ""
    if proc.stdout:
        proc.stdout.close()
    if proc.stderr:
        proc.stderr.close()
    exit_code = os.waitstatus_to_exitcode(status)
    if exit_code != 0:
        raise RuntimeError(f"Command {cmd} failed ({exit_code}): {stderr_data}")
    parsed = json.loads(stdout_data.strip())
    rss_kb = rusage.ru_maxrss
    parsed["rss_mb"] = round(rss_kb / 1024.0, 2)
    return parsed


def bar_width(val, max_val, max_px=300):
    if max_val <= 0:
        return 4
    w = (val / max_val) * max_px
    return max(4, round(w, 1))


def total_ms(d: dict) -> int:
    return (
        d["insert_ms"]
        + d["search_ms"]
        + d["filter_ms"]
        + d["rerank_ms"]
        + d["graph_ms"]
        + d["update_ms"]
        + d["delete_ms"]
    )


def build_svg(data: dict) -> str:
    nat = data["memora_native"]
    interp = data["memora_interpreter"]
    py = data["mem0_python"]

    nat_total = max(1, total_ms(nat))
    interp_total = max(1, total_ms(interp))
    py_total = max(1, total_ms(py))

    # 500 inserts + 3 searches + 100 graph ops + 50 updates + 1 scope delete = 654 ops
    total_ops = 654
    nat_ops = round(total_ops / (nat_total / 1000.0))
    interp_ops = round(total_ops / (interp_total / 1000.0))
    py_ops = round(total_ops / (py_total / 1000.0))

    cold_nat = data["cold_native_ms"]
    cold_py = data["cold_py_ms"]
    max_cold = max(cold_nat, cold_py, 1.0)
    max_rss = max(nat["rss_mb"], interp["rss_mb"], py["rss_mb"], 1.0)
    max_total = max(nat_total, interp_total, py_total, 1)

    ops = [
        ("500 Inserts + History", nat["insert_ms"], interp["insert_ms"], py["insert_ms"]),
        ("Top-10 Cosine Search", nat["search_ms"], interp["search_ms"], py["search_ms"]),
        ("Filtered Search ($in+$gt)", nat["filter_ms"], interp["filter_ms"], py["filter_ms"]),
        ("Lexical Rerank (Top-30)", nat["rerank_ms"], interp["rerank_ms"], py["rerank_ms"]),
        ("100 Graph Ops + 1-Hop", nat["graph_ms"], interp["graph_ms"], py["graph_ms"]),
        ("50 Updates", nat["update_ms"], interp["update_ms"], py["update_ms"]),
        ("Scope Delete", nat["delete_ms"], interp["delete_ms"], py["delete_ms"]),
    ]

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 690" width="960" height="690" role="img" aria-labelledby="bench-title bench-desc">',
        '  <title id="bench-title">Memora Native vs Mem0 Python Full Benchmark</title>',
        '  <desc id="bench-desc">Measured binary size, cold-start, peak RAM (RSS), throughput, and per-operation breakdown.</desc>',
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
        '  <rect class="bg" x="0" y="0" width="960" height="690" rx="12"/>',
        '  <text class="title" x="28" y="36">Memora v1.2.0 (Mora Native) vs Mem0 (Python SQLiteManager)</text>',
        f'  <text class="subtitle" x="28" y="56">Linux x86_64 | Native Binary: {data["binary_kb"]} KB ELF64 | 654-Op Suite: 500 Inserts+History, Cosine, Filter, Rerank, 100 Graph, 50 Updates, Delete</text>',
        '',
        '  <!-- Legend -->',
        '  <rect class="accent" x="28" y="72" width="12" height="12" rx="2"/>',
        '  <text class="label" x="46" y="82">Memora v1.2.0 Native (--native)</text>',
        '  <rect class="mid" x="224" y="72" width="12" height="12" rx="2"/>',
        '  <text class="label" x="242" y="82">Memora Interpreter (mora run)</text>',
        '  <rect class="base" x="456" y="72" width="12" height="12" rx="2"/>',
        '  <text class="label" x="474" y="82">Mem0 Python (SQLiteManager)</text>',
        '',
        '  <!-- Panel 1: Cold-Start -->',
        '  <rect class="card" x="28" y="98" width="290" height="150" rx="8"/>',
        '  <text class="panel-title" x="44" y="122">1. CLI Cold-Start (ms)</text>',
        '  <text class="label" x="44" y="152">Memora Native</text>',
        '  <rect class="track" x="44" y="160" width="190" height="13" rx="3"/>',
        f'  <rect class="accent" x="44" y="160" width="{bar_width(cold_nat, max_cold, 190)}" height="13" rx="3"/>',
        f'  <text class="val" x="242" y="171">{cold_nat:.2f} ms</text>',
        '  <text class="label" x="44" y="198">Python3 stdlib</text>',
        '  <rect class="track" x="44" y="206" width="190" height="13" rx="3"/>',
        f'  <rect class="base" x="44" y="206" width="{bar_width(cold_py, max_cold, 190)}" height="13" rx="3"/>',
        f'  <text class="val" x="242" y="217">{cold_py:.2f} ms</text>',
        '',
        '  <!-- Panel 2: Peak RAM (RSS) -->',
        '  <rect class="card" x="334" y="98" width="292" height="150" rx="8"/>',
        '  <text class="panel-title" x="350" y="122">2. Peak RAM / RSS (MB)</text>',
        '  <text class="label" x="350" y="150">Native</text>',
        '  <rect class="track" x="418" y="140" width="130" height="12" rx="3"/>',
        f'  <rect class="accent" x="418" y="140" width="{bar_width(nat["rss_mb"], max_rss, 130)}" height="12" rx="3"/>',
        f'  <text class="val" x="556" y="150">{nat["rss_mb"]:.1f} MB</text>',
        '  <text class="label" x="350" y="182">Interp</text>',
        '  <rect class="track" x="418" y="172" width="130" height="12" rx="3"/>',
        f'  <rect class="mid" x="418" y="172" width="{bar_width(interp["rss_mb"], max_rss, 130)}" height="12" rx="3"/>',
        f'  <text class="val" x="556" y="182">{interp["rss_mb"]:.1f} MB</text>',
        '  <text class="label" x="350" y="214">Mem0 Py</text>',
        '  <rect class="track" x="418" y="204" width="130" height="12" rx="3"/>',
        f'  <rect class="base" x="418" y="204" width="{bar_width(py["rss_mb"], max_rss, 130)}" height="12" rx="3"/>',
        f'  <text class="val" x="556" y="214">{py["rss_mb"]:.1f} MB</text>',
        '',
        '  <!-- Panel 3: Total Workload & Throughput -->',
        '  <rect class="card" x="642" y="98" width="290" height="150" rx="8"/>',
        '  <text class="panel-title" x="658" y="122">3. Total Time &amp; Throughput</text>',
        '  <text class="label" x="658" y="150">Native</text>',
        '  <rect class="track" x="714" y="140" width="105" height="12" rx="3"/>',
        f'  <rect class="accent" x="714" y="140" width="{bar_width(nat_total, max_total, 105)}" height="12" rx="3"/>',
        f'  <text class="val" x="826" y="150">{nat_total}ms ({nat_ops}/s)</text>',
        '  <text class="label" x="658" y="182">Interp</text>',
        '  <rect class="track" x="714" y="172" width="105" height="12" rx="3"/>',
        f'  <rect class="mid" x="714" y="172" width="{bar_width(interp_total, max_total, 105)}" height="12" rx="3"/>',
        f'  <text class="val" x="826" y="182">{interp_total}ms ({interp_ops}/s)</text>',
        '  <text class="label" x="658" y="214">Mem0 Py</text>',
        '  <rect class="track" x="714" y="204" width="105" height="12" rx="3"/>',
        f'  <rect class="base" x="714" y="204" width="{bar_width(py_total, max_total, 105)}" height="12" rx="3"/>',
        f'  <text class="val" x="826" y="214">{py_total}ms ({py_ops}/s)</text>',
        '',
        '  <!-- Panel 4: Operation Breakdown -->',
        '  <rect class="card" x="28" y="264" width="904" height="398" rx="8"/>',
        '  <text class="panel-title" x="46" y="290">4. Operation Breakdown (ms, lower is faster)</text>',
        '  <text class="muted" x="255" y="312">Memora Native</text>',
        '  <text class="muted" x="485" y="312">Memora Interpreter</text>',
        '  <text class="muted" x="715" y="312">Mem0 Python</text>',
    ]

    y = 344
    for op_name, v_nat, v_int, v_py in ops:
        op_max = max(v_nat, v_int, v_py, 1)
        lines.append(f'  <text class="label" x="46" y="{y}">{op_name}</text>')
        bx, bw = 255, 160
        lines.append(f'  <rect class="track" x="{bx}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="accent" x="{bx}" y="{y - 10}" width="{bar_width(v_nat, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{bx + bw + 6}" y="{y}">{v_nat} ms</text>')

        ix = 485
        lines.append(f'  <rect class="track" x="{ix}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="mid" x="{ix}" y="{y - 10}" width="{bar_width(v_int, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{ix + bw + 6}" y="{y}">{v_int} ms</text>')

        px = 715
        lines.append(f'  <rect class="track" x="{px}" y="{y - 10}" width="{bw}" height="11" rx="2"/>')
        lines.append(f'  <rect class="base" x="{px}" y="{y - 10}" width="{bar_width(v_py, op_max, bw)}" height="11" rx="2"/>')
        lines.append(f'  <text class="val" x="{px + bw + 6}" y="{y}">{v_py} ms</text>')
        y += 42

    lines.append('  <text class="muted" x="46" y="646">Generated by compare/generate_svg.py via compare/run_compare.sh (Peak RSS via OS wait4)</text>')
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

    memora_native = run_with_rss([bench_bin])
    memora_interpreter = run_with_rss(["mora", "run", "compare/bench_memora.mr"])
    mem0_python = run_with_rss(["python3", "compare/bench_mem0.py"])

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
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
