#!/usr/bin/env python3
"""Generate compare/benchmark_real_api.svg from /tmp/real_api_compare_results.json."""

import json
import os
import sys
import xml.etree.ElementTree as ET


def bar_width(val: float, max_val: float, max_px: int) -> float:
    if max_val <= 0:
        return 4.0
    w = (val / max_val) * max_px
    return max(4.0, round(w, 1))


def build_svg(report: dict) -> str:
    cfg = report["config"]
    mr = report["memora"]
    m0 = report["mem0"]

    llm = cfg["llm_model"]
    emb = cfg["embed_model"]
    dims = cfg["embed_dims"]

    max_startup = max(mr["startup_ms"], m0["startup_ms"], 1.0)
    max_idle = max(mr["idle_rss_mb"], m0["idle_rss_mb"], 1.0)
    max_peak = max(mr["peak_rss_mb"], m0["peak_rss_mb"], 1.0)

    startup_ratio = round(m0["startup_ms"] / max(mr["startup_ms"], 0.1), 1)
    idle_ratio = round(m0["idle_rss_mb"] / max(mr["idle_rss_mb"], 0.1), 1)
    peak_ratio = round(m0["peak_rss_mb"] / max(mr["peak_rss_mb"], 0.1), 1)

    rows = [
        ("File Ingest 3 Chunks (infer=false)", mr["file_raw_total_ms"], m0["file_raw_total_ms"], "ms"),
        ("Semantic Search Avg (6 queries)", mr["search_avg_ms"], m0["search_avg_ms"], "ms"),
        ("Update (re-embed 3072-dim)", mr["crud"]["update_ms"], m0["crud"]["update_ms"], "ms"),
        ("Storage Disk Footprint", mr["disk_kb"], m0["disk_kb"], "KB"),
    ]

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" width="960" height="560" role="img" aria-labelledby="real-bench-title real-bench-desc">',
        '  <title id="real-bench-title">Memora v1.0.0 vs Mem0 v2.2.1 Real-API Benchmark</title>',
        '  <desc id="real-bench-desc">Measured startup time, idle RAM, peak RAM, file ingestion, semantic search, update latency, and disk footprint with live LLM and 3072-dim embedding APIs.</desc>',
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
        '      .accent-txt { fill: #2DC49A; font-family: ui-monospace, monospace; font-size: 11px; font-weight: 700; }',
        '      .accent { fill: #2DC49A; }',
        '      .base { fill: #4A5260; }',
        '      .track { fill: #1E232B; }',
        '    </style>',
        '  </defs>',
        '  <rect class="bg" x="0" y="0" width="960" height="560" rx="12"/>',
        '  <text class="title" x="28" y="36">Memora v1.0.0 (Native REST) vs Mem0 v2.2.1 (Python SDK + Qdrant)</text>',
        f'  <text class="subtitle" x="28" y="56">Real-API Benchmark (v1.0.0) | LLM: {llm} | Embedder: {emb} ({dims} dims)</text>',
        '',
        '  <!-- Legend -->',
        '  <rect class="accent" x="28" y="72" width="12" height="12" rx="2"/>',
        '  <text class="label" x="46" y="82">Memora v1.0.0 Native (REST)</text>',
        '  <rect class="base" x="258" y="72" width="12" height="12" rx="2"/>',
        '  <text class="label" x="276" y="82">Mem0 v2.2.1 (Python SDK + Qdrant Local)</text>',
        '',
        '  <!-- Panel 1: Startup / Init Time -->',
        '  <rect class="card" x="28" y="98" width="290" height="150" rx="8"/>',
        '  <text class="panel-title" x="44" y="122">1. Startup / Init Time (ms)</text>',
        f'  <text class="accent-txt" x="218" y="122">{startup_ratio}x faster</text>',
        '  <text class="label" x="44" y="152">Memora</text>',
        '  <rect class="track" x="44" y="160" width="180" height="13" rx="3"/>',
        f'  <rect class="accent" x="44" y="160" width="{bar_width(mr["startup_ms"], max_startup, 180)}" height="13" rx="3"/>',
        f'  <text class="val" x="232" y="171">{mr["startup_ms"]:.1f} ms</text>',
        '  <text class="label" x="44" y="198">Mem0 SDK</text>',
        '  <rect class="track" x="44" y="206" width="180" height="13" rx="3"/>',
        f'  <rect class="base" x="44" y="206" width="{bar_width(m0["startup_ms"], max_startup, 180)}" height="13" rx="3"/>',
        f'  <text class="val" x="232" y="217">{m0["startup_ms"]:.1f} ms</text>',
        '',
        '  <!-- Panel 2: Idle RAM -->',
        '  <rect class="card" x="334" y="98" width="292" height="150" rx="8"/>',
        '  <text class="panel-title" x="350" y="122">2. Idle RAM / VmRSS (MB)</text>',
        f'  <text class="accent-txt" x="524" y="122">{idle_ratio}x smaller</text>',
        '  <text class="label" x="350" y="152">Memora</text>',
        '  <rect class="track" x="350" y="160" width="175" height="13" rx="3"/>',
        f'  <rect class="accent" x="350" y="160" width="{bar_width(mr["idle_rss_mb"], max_idle, 175)}" height="13" rx="3"/>',
        f'  <text class="val" x="533" y="171">{mr["idle_rss_mb"]:.2f} MB</text>',
        '  <text class="label" x="350" y="198">Mem0 SDK</text>',
        '  <rect class="track" x="350" y="206" width="175" height="13" rx="3"/>',
        f'  <rect class="base" x="350" y="206" width="{bar_width(m0["idle_rss_mb"], max_idle, 175)}" height="13" rx="3"/>',
        f'  <text class="val" x="533" y="217">{m0["idle_rss_mb"]:.2f} MB</text>',
        '',
        '  <!-- Panel 3: Peak RAM -->',
        '  <rect class="card" x="642" y="98" width="290" height="150" rx="8"/>',
        '  <text class="panel-title" x="658" y="122">3. Peak RAM / VmHWM (MB)</text>',
        f'  <text class="accent-txt" x="832" y="122">{peak_ratio}x smaller</text>',
        '  <text class="label" x="658" y="152">Memora</text>',
        '  <rect class="track" x="658" y="160" width="175" height="13" rx="3"/>',
        f'  <rect class="accent" x="658" y="160" width="{bar_width(mr["peak_rss_mb"], max_peak, 175)}" height="13" rx="3"/>',
        f'  <text class="val" x="841" y="171">{mr["peak_rss_mb"]:.2f} MB</text>',
        '  <text class="label" x="658" y="198">Mem0 SDK</text>',
        '  <rect class="track" x="658" y="206" width="175" height="13" rx="3"/>',
        f'  <rect class="base" x="658" y="206" width="{bar_width(m0["peak_rss_mb"], max_peak, 175)}" height="13" rx="3"/>',
        f'  <text class="val" x="841" y="217">{m0["peak_rss_mb"]:.2f} MB</text>',
        '',
        '  <!-- Panel 4: Operations & Storage Breakdown -->',
        '  <rect class="card" x="28" y="266" width="904" height="266" rx="8"/>',
        '  <text class="panel-title" x="44" y="292">4. Real-API Operations &amp; Storage Breakdown (v1.0.0)</text>',
        '  <text class="muted" x="44" y="310">Lower is better. Network-bound latency reflects live remote API round-trips (Memora via REST vs Mem0 in-process).</text>',
    ]

    y = 338
    for label, v_mr, v_m0, unit in rows:
        mx = max(v_mr, v_m0, 1.0)
        w_mr = bar_width(v_mr, mx, 470)
        w_m0 = bar_width(v_m0, mx, 470)
        lines.extend([
            f'  <text class="label" x="44" y="{y + 12}">{label}</text>',
            f'  <rect class="track" x="315" y="{y}" width="470" height="10" rx="2"/>',
            f'  <rect class="accent" x="315" y="{y}" width="{w_mr}" height="10" rx="2"/>',
            f'  <text class="val" x="795" y="{y + 9}">{v_mr:.1f} {unit}</text>',
            f'  <rect class="track" x="315" y="{y + 14}" width="470" height="10" rx="2"/>',
            f'  <rect class="base" x="315" y="{y + 14}" width="{w_m0}" height="10" rx="2"/>',
            f'  <text class="muted" x="795" y="{y + 23}">{v_m0:.1f} {unit}</text>',
        ])
        y += 42

    lines.extend([
        '  <text class="muted" x="44" y="516">Facts extracted: Memora 6 vs Mem0 5 | Bilingual ID query Top-1: Memora HIT, Mem0 missed | Vector BLOB &amp; TLS pooling planned for v1.1.0</text>',
        '</svg>',
        '',
    ])
    return "\n".join(lines)


def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else "/tmp/real_api_compare_results.json"
    with open(json_path, "r", encoding="utf-8") as f:
        report = json.load(f)

    svg = build_svg(report)
    ET.fromstring(svg)

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark_real_api.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
