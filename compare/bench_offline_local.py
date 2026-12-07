#!/usr/bin/env python3
"""Zero-internet offline benchmark for Memora (MEMORA_EMBED_PROVIDER=local, 0 HTTP/Ollama/Python)."""

import json
import os
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request


def read_proc_mem_kb(pid: int) -> dict:
    info = {"VmRSS": 0, "VmHWM": 0}
    try:
        with open(f"/proc/{pid}/status", "r", encoding="utf-8") as f:
            for line in f:
                for key in ("VmRSS:", "VmHWM:"):
                    if line.startswith(key):
                        parts = line.split()
                        if len(parts) >= 2 and parts[1].isdigit():
                            info[key[:-1]] = int(parts[1])
    except OSError:
        pass
    return info


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def http_json(url: str, method: str = "GET", body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method=method)
    with urllib.request.urlopen(req, timeout=10) as resp:
        raw = resp.read().decode("utf-8")
        return resp.status, json.loads(raw) if raw else {}


def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    memora_bin = os.path.join(repo_root, "memora")
    tmp_dir = tempfile.mkdtemp(prefix="bench_offline_local_")
    db_path = os.path.join(tmp_dir, "offline.db")

    port = find_free_port()
    addr = f"127.0.0.1:{port}"
    base_url = f"http://{addr}"

    env = os.environ.copy()
    env["MEMORA_DB_PATH"] = db_path
    env["MEMORA_EMBED_PROVIDER"] = "local"
    env["MEMORA_EMBED_DIMS"] = "384"
    env["MEMORA_ENABLE_RERANK"] = "true"
    env["MEMORA_LANG"] = "en"

    t0 = time.perf_counter()
    proc = subprocess.Popen([memora_bin, "serve", "--addr", addr], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for _ in range(100):
            try:
                st, d = http_json(f"{base_url}/health")
                if st == 200 and d.get("status") == "ok":
                    break
            except Exception:
                time.sleep(0.01)
        startup_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        idle_rss_mb = round(read_proc_mem_kb(proc.pid)["VmRSS"] / 1024.0, 2)

        docs = [
            "Budi is a backend systems engineer in Jakarta who prefers Rust and Mora over Docker.",
            "Untuk deployment server produksi, gunakan single binary di Linux Ubuntu dengan SQLite WAL.",
            "Memora supports 14 MCP tools, Web Dashboard, OpenAPI 3.0.3, and Always-On lifecycle hooks.",
            "Favorite code editor is Neovim with strict test-driven development.",
            "Memora q8: quantization shrinks SQLite vector storage by more than 3x.",
        ] * 10  # 50 offline memories

        t_add0 = time.perf_counter()
        for idx, text in enumerate(docs):
            st, _ = http_json(
                f"{base_url}/memories",
                method="POST",
                body={"messages": [{"role": "user", "content": text}], "user_id": "edge_user", "infer": False, "metadata": {"i": str(idx)}},
            )
            assert st == 200
        add_total_ms = round((time.perf_counter() - t_add0) * 1000.0, 2)

        queries = [
            "Rust Mora backend engineer Jakarta",
            "deployment Linux Ubuntu SQLite WAL",
            "MCP tools OpenAPI Web Dashboard",
            "Neovim editor test-driven development",
            "q8 quantization SQLite vector storage",
        ]
        t_q0 = time.perf_counter()
        top1_hits = []
        for q in queries:
            st, res = http_json(f"{base_url}/search", method="POST", body={"query": q, "user_id": "edge_user", "limit": 3})
            assert st == 200
            items = res.get("results", [])
            top1_hits.append((q, items[0]["memory"][:65] if items else "", round(items[0]["score"], 4) if items else 0.0))
        search_avg_ms = round(((time.perf_counter() - t_q0) * 1000.0) / len(queries), 2)

        peak_rss_mb = round(read_proc_mem_kb(proc.pid)["VmHWM"] / 1024.0, 2)
        db_kb = round(os.path.getsize(db_path) / 1024.0, 1)

        print("=== MEMORA ZERO-INTERNET EDGE BENCHMARK (MEMORA_EMBED_PROVIDER=local, 384-dim q8:) ===")
        print(f"Startup: {startup_ms} ms | Idle RSS: {idle_rss_mb} MB | Peak RSS: {peak_rss_mb} MB | DB (50 docs): {db_kb} KB")
        print(f"Ingest 50 docs (HTTP + local embed + q8: SQLite): {add_total_ms} ms ({round(add_total_ms / 50.0, 2)} ms/doc)")
        print(f"Search Avg (5 queries across 50 docs): {search_avg_ms} ms")
        for q, mem_txt, sc in top1_hits:
            print(f"  Q: {q} -> ({sc}) {mem_txt}")
    finally:
        proc.terminate()
        proc.wait(timeout=5)
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
