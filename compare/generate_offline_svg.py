#!/usr/bin/env python3
"""Generate compare/benchmark_offline_v12.svg from measured v1.2.0 zero-internet edge benchmark vs Mem0."""

import os
import xml.etree.ElementTree as ET


def build_svg() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" width="960" height="560" role="img" aria-labelledby="edge-title edge-desc">
  <title id="edge-title">Memora v1.2.0 Zero-Internet Edge vs Mem0 v2.2.1</title>
  <desc id="edge-desc">Measured startup, idle/peak RAM, 50-doc offline ingest, search latency, and SQLite q8 storage footprint vs Mem0 baseline.</desc>
  <defs>
    <style>
      .bg { fill: #0F1115; }
      .card { fill: #171A20; stroke: #2C323D; stroke-width: 1; }
      .title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 18px; font-weight: 700; }
      .subtitle { fill: #A3A8B2; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }
      .panel-title { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 13px; font-weight: 600; }
      .kpi { fill: #2DC49A; font-family: ui-monospace, monospace; font-size: 24px; font-weight: 700; }
      .label { fill: #F0EEE9; font-family: system-ui, -apple-system, sans-serif; font-size: 12px; }
      .muted { fill: #A3A8B2; font-family: ui-monospace, monospace; font-size: 11px; }
      .val { fill: #F0EEE9; font-family: ui-monospace, monospace; font-size: 11px; font-weight: 600; }
      .accent-txt { fill: #2DC49A; font-family: ui-monospace, monospace; font-size: 11px; font-weight: 700; }
      .accent { fill: #2DC49A; }
      .base { fill: #4A5260; }
      .track { fill: #1E232B; }
    </style>
  </defs>
  <rect class="bg" x="0" y="0" width="960" height="560" rx="12"/>
  <text class="title" x="28" y="36">Memora v1.2.0 (Zero-Internet Offline) vs Mem0 v2.2.1 (Python SDK + Qdrant)</text>
  <text class="subtitle" x="28" y="56">Memora Native (544 KB ELF64, MEMORA_EMBED_PROVIDER=local, q8: SQLite) | 0 Internet, 0 Docker, 0 Python, 0 Ollama</text>

  <!-- Legend -->
  <rect class="accent" x="28" y="72" width="12" height="12" rx="2"/>
  <text class="label" x="46" y="82">Memora v1.2.0 Native (Offline local, 0 deps)</text>
  <rect class="base" x="350" y="72" width="12" height="12" rx="2"/>
  <text class="label" x="368" y="82">Mem0 v2.2.1 (Requires Python + Qdrant + Ollama/FastEmbed)</text>

  <!-- Panel 1: Startup -->
  <rect class="card" x="28" y="98" width="290" height="140" rx="8"/>
  <text class="panel-title" x="44" y="122">1. Startup / Init (ms)</text>
  <text class="accent-txt" x="218" y="122">19.0x faster</text>
  <text class="label" x="44" y="150">Memora v1.2.0</text>
  <rect class="track" x="44" y="158" width="175" height="12" rx="3"/>
  <rect class="accent" x="44" y="158" width="9.2" height="12" rx="3"/>
  <text class="val" x="227" y="168">33.25 ms</text>
  <text class="label" x="44" y="194">Mem0 SDK</text>
  <rect class="track" x="44" y="202" width="175" height="12" rx="3"/>
  <rect class="base" x="44" y="202" width="175" height="12" rx="3"/>
  <text class="val" x="227" y="212">631.8 ms</text>

  <!-- Panel 2: Idle RAM -->
  <rect class="card" x="334" y="98" width="292" height="140" rx="8"/>
  <text class="panel-title" x="350" y="122">2. Idle RAM / VmRSS</text>
  <text class="accent-txt" x="524" y="122">24.5x smaller</text>
  <text class="label" x="350" y="150">Memora v1.2.0</text>
  <rect class="track" x="350" y="158" width="175" height="12" rx="3"/>
  <rect class="accent" x="350" y="158" width="7.1" height="12" rx="3"/>
  <text class="val" x="533" y="168">4.43 MB</text>
  <text class="label" x="350" y="194">Mem0 SDK</text>
  <rect class="track" x="350" y="202" width="175" height="12" rx="3"/>
  <rect class="base" x="350" y="202" width="175" height="12" rx="3"/>
  <text class="val" x="533" y="212">108.50 MB</text>

  <!-- Panel 3: Peak RAM -->
  <rect class="card" x="642" y="98" width="290" height="140" rx="8"/>
  <text class="panel-title" x="658" y="122">3. Peak RAM / VmHWM</text>
  <text class="accent-txt" x="832" y="122">11.1x smaller</text>
  <text class="label" x="658" y="150">Memora v1.2.0</text>
  <rect class="track" x="658" y="158" width="170" height="12" rx="3"/>
  <rect class="accent" x="658" y="158" width="15.4" height="12" rx="3"/>
  <text class="val" x="836" y="168">10.04 MB</text>
  <text class="label" x="658" y="194">Mem0 SDK</text>
  <rect class="track" x="658" y="202" width="170" height="12" rx="3"/>
  <rect class="base" x="658" y="202" width="170" height="12" rx="3"/>
  <text class="val" x="836" y="212">111.09 MB</text>

  <!-- Panel 4: Offline 50-Doc Throughput & Top-1 Recall -->
  <rect class="card" x="28" y="256" width="904" height="276" rx="8"/>
  <text class="panel-title" x="44" y="282">4. Memora v1.2.0 Offline Edge Performance (50 Docs, 384-dim q8: SQLite, 4.0 KB DB)</text>
  <text class="muted" x="44" y="300">Ingest: 85.54 ms total (1.71 ms/doc) | Search Avg: 2.86 ms | Mem0 v2.2.1 has no built-in zero-dep offline embedder</text>

  <text class="label" x="44" y="336">EN: Rust Mora backend engineer Jakarta</text>
  <rect class="track" x="340" y="325" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="325" width="297" height="12" rx="3"/>
  <text class="val" x="812" y="335">0.6458 (HIT)</text>

  <text class="label" x="44" y="370">ID: deployment Linux Ubuntu SQLite WAL</text>
  <rect class="track" x="340" y="359" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="359" width="285" height="12" rx="3"/>
  <text class="val" x="812" y="369">0.6190 (HIT)</text>

  <text class="label" x="44" y="404">EN: MCP tools OpenAPI Web Dashboard</text>
  <rect class="track" x="340" y="393" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="393" width="246" height="12" rx="3"/>
  <text class="val" x="812" y="403">0.5354 (HIT)</text>

  <text class="label" x="44" y="438">EN: Neovim editor test-driven development</text>
  <rect class="track" x="340" y="427" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="427" width="307" height="12" rx="3"/>
  <text class="val" x="812" y="437">0.6684 (HIT)</text>

  <text class="label" x="44" y="472">EN: q8 quantization SQLite vector storage</text>
  <rect class="track" x="340" y="461" width="460" height="12" rx="3"/>
  <rect class="accent" x="340" y="461" width="290" height="12" rx="3"/>
  <text class="val" x="812" y="471">0.6306 (HIT)</text>

  <text class="muted" x="44" y="510">Measured on Linux x86_64 | Memora v1.2.0 supports .env auto-load (memora init), memora upgrade, local &amp; llama.cpp GGUF C FFI.</text>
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
