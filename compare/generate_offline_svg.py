#!/usr/bin/env python3
"""Generate compare/benchmark_offline_v12.svg from measured v1.2.0 zero-internet edge benchmark."""

import os
import xml.etree.ElementTree as ET


def build_svg() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 440" width="960" height="440" role="img" aria-labelledby="edge-title edge-desc">
  <title id="edge-title">Memora v1.2.0 Zero-Internet Offline Edge Benchmark</title>
  <desc id="edge-desc">Measured startup, idle/peak RAM, 50-doc ingest, search latency, and SQLite q8 storage footprint with MEMORA_EMBED_PROVIDER=local.</desc>
  <defs>
    <style>
      .bg { fill: #0F1115; }
      .card { fill: #171A20; stroke: #2C323D; stroke-width: 1; }
      .title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 18px; font-weight: 700; }
      .subtitle { fill: #A3A8B2; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }
      .panel-title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 13px; font-weight: 600; }
      .kpi { fill: #2DC49A; font-family: ui-monospace, monospace; font-size: 26px; font-weight: 700; }
      .label { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }
      .muted { fill: #A3A8B2; font-family: ui-monospace, monospace; font-size: 11px; }
      .val { fill: #F0EEE9; font-family: ui-monospace, monospace; font-size: 11px; font-weight: 600; }
      .accent { fill: #2DC49A; }
      .track { fill: #1E232B; }
    </style>
  </defs>
  <rect class="bg" x="0" y="0" width="960" height="440" rx="12"/>
  <text class="title" x="28" y="36">Memora v1.2.0 — Zero-Internet Edge Benchmark (MEMORA_EMBED_PROVIDER=local)</text>
  <text class="subtitle" x="28" y="56">100% Pure Mora Native Binary (544 KB ELF64) | 0 Internet, 0 Docker, 0 Python, 0 Ollama | 384-dim q8: SQLite WAL</text>

  <!-- KPI 1 -->
  <rect class="card" x="28" y="78" width="214" height="106" rx="8"/>
  <text class="panel-title" x="44" y="102">Idle RAM (VmRSS)</text>
  <text class="kpi" x="44" y="140">4.43 MB</text>
  <text class="muted" x="44" y="164">Peak RSS: 10.04 MB</text>

  <!-- KPI 2 -->
  <rect class="card" x="258" y="78" width="214" height="106" rx="8"/>
  <text class="panel-title" x="274" y="102">Ingest (50 Docs)</text>
  <text class="kpi" x="274" y="140">1.71 ms/doc</text>
  <text class="muted" x="274" y="164">Total: 85.54 ms (HTTP+q8)</text>

  <!-- KPI 3 -->
  <rect class="card" x="488" y="78" width="214" height="106" rx="8"/>
  <text class="panel-title" x="504" y="102">Search Avg (5 Queries)</text>
  <text class="kpi" x="504" y="140">2.86 ms</text>
  <text class="muted" x="504" y="164">5/5 Top-1 Accurate</text>

  <!-- KPI 4 -->
  <rect class="card" x="718" y="78" width="214" height="106" rx="8"/>
  <text class="panel-title" x="734" y="102">SQLite DB (50 Docs)</text>
  <text class="kpi" x="734" y="140">4.0 KB</text>
  <text class="muted" x="734" y="164">Startup: 33.25 ms</text>

  <!-- Top-1 Retrieval Accuracy Bars -->
  <rect class="card" x="28" y="202" width="904" height="210" rx="8"/>
  <text class="panel-title" x="44" y="228">Top-1 Bilingual Retrieval Scores Across 50 Offline Memories (0.7*vec + 0.3*lex)</text>

  <text class="label" x="44" y="260">EN: Rust Mora backend engineer Jakarta</text>
  <rect class="track" x="340" y="249" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="249" width="297" height="12" rx="3"/>
  <text class="val" x="812" y="259">0.6458 (HIT)</text>

  <text class="label" x="44" y="290">ID: deployment Linux Ubuntu SQLite WAL</text>
  <rect class="track" x="340" y="279" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="279" width="285" height="12" rx="3"/>
  <text class="val" x="812" y="289">0.6190 (HIT)</text>

  <text class="label" x="44" y="320">EN: MCP tools OpenAPI Web Dashboard</text>
  <rect class="track" x="340" y="309" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="309" width="246" height="12" rx="3"/>
  <text class="val" x="812" y="319">0.5354 (HIT)</text>

  <text class="label" x="44" y="350">EN: Neovim editor test-driven development</text>
  <rect class="track" x="340" y="339" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="339" width="307" height="12" rx="3"/>
  <text class="val" x="812" y="349">0.6684 (HIT)</text>

  <text class="label" x="44" y="380">EN: q8 quantization SQLite vector storage</text>
  <rect class="track" x="340" y="369" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="369" width="290" height="12" rx="3"/>
  <text class="val" x="812" y="379">0.6306 (HIT)</text>
</svg>
"""
    ET.fromstring(svg)
    return svg


def main():
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "benchmark_offline_v12.svg")
    svg = build_svg()
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {out_path} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
