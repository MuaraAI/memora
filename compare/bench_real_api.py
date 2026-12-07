#!/usr/bin/env python3
"""Head-to-head real-API benchmark: Memora (native binary) vs Mem0 (Python SDK).

All credentials and endpoints are read from environment variables:
  BENCH_API_KEY     (required)
  BENCH_BASE_URL    (required, OpenAI-compatible /v1 endpoint)
  BENCH_LLM_MODEL   (default: gpt-4o-mini)
  BENCH_EMBED_MODEL (default: text-embedding-3-large)
  BENCH_EMBED_DIMS  (default: 3072)
"""

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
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


def dir_size_bytes(path: str) -> int:
    total = 0
    if not os.path.exists(path):
        return 0
    if os.path.isfile(path):
        return os.path.getsize(path)
    for root, _, files in os.walk(path):
        for fn in files:
            fp = os.path.join(root, fn)
            try:
                total += os.path.getsize(fp)
            except OSError:
                pass
    return total


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def http_json(url: str, method: str = "GET", body=None, timeout: int = 300):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8")
        try:
            parsed = json.loads(raw) if raw else {}
        except Exception:
            parsed = {"raw": raw}
        return e.code, parsed


def wait_for_memora_health(base_url: str, proc: subprocess.Popen):
    for _ in range(100):
        if proc.poll() is not None:
            out, err = proc.communicate()
            raise RuntimeError(f"Memora exited early ({proc.returncode}): {out.decode()} {err.decode()}")
        try:
            st, data = http_json(f"{base_url}/health", timeout=2)
            if st == 200 and data.get("status") == "ok":
                return
        except Exception:
            pass
        time.sleep(0.02)
    raise RuntimeError("Memora REST server did not become healthy in time")


def load_readme_chunks(readme_path: str) -> list:
    with open(readme_path, "r", encoding="utf-8") as f:
        text = f.read()
    sections = text.split("\n## ")
    chunks = []
    for i, sec in enumerate(sections):
        block = sec if i == 0 else "## " + sec
        block = block.strip()
        if len(block) > 780:
            block = block[:780]
        if block:
            chunks.append(block)
        if len(chunks) >= 3:
            break
    while len(chunks) < 3:
        chunks.append(text[:700])
    return chunks


CONVERSATIONS = [
    "Hi, I'm Budi, a backend systems engineer in Jakarta. I prefer Rust and Mora over Docker, use Neovim as my main editor, follow strict TDD, dan untuk deployment server produksi saya pindah dari PostgreSQL ke single binary di Linux Ubuntu dengan SQLite WAL.",
]

QUERIES = [
    ("EN exact (lang/stack)", "What programming language and stack does the user prefer?"),
    ("EN file recall (size/RAM)", "How big is the Memora binary and how much RAM does it use?"),
    ("ID bilingual (deployment)", "Preferensi deployment server yang dipakai user apa?"),
    ("Contradiction/update", "What database or editor does the user currently use?"),
    ("EN file recall (quickstart)", "How do I build and run Memora from source?"),
    ("Negative/irrelevant", "Recipe for chocolate cake"),
]


def bench_memora(
    memora_bin: str,
    work_dir: str,
    base_url: str,
    api_key: str,
    llm_model: str,
    embed_model: str,
    readme_chunks: list,
) -> dict:
    db_path = os.path.join(work_dir, "memora.db")
    port = find_free_port()
    addr = f"127.0.0.1:{port}"
    srv_url = f"http://{addr}"

    env = os.environ.copy()
    env["MEMORA_DB_PATH"] = db_path
    env["MEMORA_LLM_PROVIDER"] = "openai"
    env["MEMORA_LLM_BASE_URL"] = base_url
    env["MEMORA_LLM_API_KEY"] = api_key
    env["MEMORA_LLM_MODEL"] = llm_model
    env["MEMORA_EMBED_PROVIDER"] = "openai"
    env["MEMORA_EMBED_BASE_URL"] = base_url
    env["MEMORA_EMBED_API_KEY"] = api_key
    env["MEMORA_EMBED_MODEL"] = embed_model
    env["MEMORA_ENABLE_RERANK"] = "true"
    env["MEMORA_LANG"] = "en"
    env["MEMORA_HTTP_TIMEOUT_MS"] = os.environ.get("MEMORA_HTTP_TIMEOUT_MS", "240000")

    def start_memora_proc():
        p_port = find_free_port()
        p_addr = f"127.0.0.1:{p_port}"
        p_url = f"http://{p_addr}"
        t0 = time.perf_counter()
        p = subprocess.Popen(
            [memora_bin, "serve", "--addr", p_addr],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        wait_for_memora_health(p_url, p)
        return p, p_url, (time.perf_counter() - t0) * 1000.0

    proc, srv_url, startup_ms = start_memora_proc()
    retries = 0

    def memora_post_with_retry(path: str, body: dict):
        nonlocal proc, srv_url, retries
        last_err = None
        for attempt in range(3):
            try:
                t0 = time.perf_counter()
                st, resp = http_json(f"{srv_url}{path}", method="POST", body=body)
                dt = (time.perf_counter() - t0) * 1000.0
                if st == 200:
                    return st, resp, dt
                last_err = RuntimeError(f"HTTP {st}: {resp}")
            except Exception as e:
                last_err = e
            if attempt < 2:
                retries += 1
                print(f"  [Memora] transient error on {path} ({last_err}); restarting server & retrying ({retries})...", flush=True)
                if proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=3)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.wait()
                proc, srv_url, _ = start_memora_proc()
        raise last_err

    try:
        idle_mem = read_proc_mem_kb(proc.pid)

        # 1. Add conversations (infer=true)
        add_latencies = []
        add_extracted_count = 0
        for idx, msg in enumerate(CONVERSATIONS):
            print(f"  [Memora] conv {idx+1}/{len(CONVERSATIONS)}...", flush=True)
            _, resp, dt = memora_post_with_retry(
                "/memories",
                {
                    "messages": [{"role": "user", "content": msg}],
                    "user_id": "bench_user",
                    "infer": True,
                    "metadata": {"turn": str(idx + 1)},
                },
            )
            add_latencies.append(round(dt, 1))
            add_extracted_count += len(resp.get("results", []))

        # 2. File ingestion: 3 chunks infer=false
        print("  [Memora] ingesting README.md chunks (3 chunks, infer=false)...", flush=True)
        file_raw_latencies = []
        for idx, chunk in enumerate(readme_chunks):
            _, _, dt = memora_post_with_retry(
                "/memories",
                {
                    "messages": [{"role": "user", "content": chunk}],
                    "user_id": "bench_user",
                    "infer": False,
                    "metadata": {"source": "README.md", "chunk": str(idx + 1)},
                },
            )
            file_raw_latencies.append(round(dt, 1))

        # 3. Search 6 queries
        print("  [Memora] running 6 semantic search queries + CRUD...", flush=True)
        search_results = []
        for label, q in QUERIES:
            t0 = time.perf_counter()
            st, resp = http_json(
                f"{srv_url}/search",
                method="POST",
                body={"query": q, "user_id": "bench_user", "limit": 3},
            )
            dt = (time.perf_counter() - t0) * 1000.0
            if st != 200:
                raise RuntimeError(f"Memora search '{label}' failed ({st}): {resp}")
            items = resp.get("results", [])
            top1_text = items[0].get("memory", "") if items else ""
            top1_score = round(float(items[0].get("score", 0.0)), 4) if items else 0.0
            search_results.append({
                "label": label,
                "query": q,
                "latency_ms": round(dt, 1),
                "count": len(items),
                "top1_score": top1_score,
                "top1_text": top1_text[:140],
            })

        # 4. CRUD: get_all, get, update, history, delete
        t0 = time.perf_counter()
        st, all_resp = http_json(f"{srv_url}/memories?user_id=bench_user&limit=100")
        get_all_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if st != 200:
            raise RuntimeError(f"Memora get_all failed ({st}): {all_resp}")
        all_items = all_resp.get("results", [])
        target_id = all_items[0]["id"]

        t0 = time.perf_counter()
        st, one_resp = http_json(f"{srv_url}/memories/{target_id}")
        get_one_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if st != 200:
            raise RuntimeError(f"Memora get failed ({st}): {one_resp}")

        t0 = time.perf_counter()
        st, upd_resp = http_json(
            f"{srv_url}/memories/{target_id}",
            method="PUT",
            body={"text": "Budi is a principal systems engineer in Jakarta building Mora compilers."},
        )
        update_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if st != 200:
            raise RuntimeError(f"Memora update failed ({st}): {upd_resp}")

        t0 = time.perf_counter()
        st, hist_resp = http_json(f"{srv_url}/memories/{target_id}/history")
        history_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if st != 200:
            raise RuntimeError(f"Memora history failed ({st}): {hist_resp}")

        t0 = time.perf_counter()
        st, del_resp = http_json(f"{srv_url}/memories/{target_id}", method="DELETE")
        delete_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if st != 200:
            raise RuntimeError(f"Memora delete failed ({st}): {del_resp}")

        peak_mem = read_proc_mem_kb(proc.pid)
        disk_bytes = dir_size_bytes(work_dir)

        return {
            "startup_ms": round(startup_ms, 1),
            "idle_rss_mb": round(idle_mem["VmRSS"] / 1024.0, 2),
            "peak_rss_mb": round(max(peak_mem["VmHWM"], peak_mem["VmRSS"]) / 1024.0, 2),
            "disk_kb": round(disk_bytes / 1024.0, 1),
            "retries": retries,
            "total_stored_before_delete": len(all_items),
            "add_conv_latencies_ms": add_latencies,
            "add_conv_total_ms": round(sum(add_latencies), 1),
            "add_conv_avg_ms": round(sum(add_latencies) / len(add_latencies), 1),
            "add_extracted_count": add_extracted_count,
            "file_raw_latencies_ms": file_raw_latencies,
            "file_raw_total_ms": round(sum(file_raw_latencies), 1),
            "search_results": search_results,
            "search_avg_ms": round(sum(x["latency_ms"] for x in search_results) / len(search_results), 1),
            "crud": {
                "get_all_ms": get_all_ms,
                "get_one_ms": get_one_ms,
                "update_ms": update_ms,
                "history_ms": history_ms,
                "delete_ms": delete_ms,
            },
        }
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def bench_mem0(
    work_dir: str,
    base_url: str,
    api_key: str,
    llm_model: str,
    embed_model: str,
    embed_dims: int,
    readme_chunks: list,
) -> dict:
    # Run Mem0 inside an isolated child Python process so startup + idle/peak RSS are measured cleanly
    worker_code = r'''
import json, os, sys, time
from mem0 import Memory

def read_mem():
    info = {"VmRSS": 0, "VmHWM": 0}
    with open(f"/proc/{os.getpid()}/status", "r", encoding="utf-8") as f:
        for line in f:
            for key in ("VmRSS:", "VmHWM:"):
                if line.startswith(key):
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        info[key[:-1]] = int(parts[1])
    return info

cfg = json.loads(sys.stdin.read())
work_dir = cfg["work_dir"]
api_key = os.environ["BENCH_API_KEY"]

t_init0 = time.perf_counter()
m = Memory.from_config({
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "bench_real",
            "path": os.path.join(work_dir, "qdrant"),
            "embedding_model_dims": cfg["embed_dims"],
        },
    },
    "llm": {
        "provider": "openai",
        "config": {
            "model": cfg["llm_model"],
            "api_key": api_key,
            "openai_base_url": cfg["base_url"],
            "temperature": 0.1,
            "max_tokens": 2000,
        },
    },
    "embedder": {
        "provider": "openai",
        "config": {
            "model": cfg["embed_model"],
            "api_key": api_key,
            "openai_base_url": cfg["base_url"],
            "embedding_dims": cfg["embed_dims"],
        },
    },
    "history_db_path": os.path.join(work_dir, "history.db"),
})
init_ms = (time.perf_counter() - t_init0) * 1000.0
idle_mem = read_mem()

retries = 0
def mem0_add_with_retry(text, infer, metadata):
    global retries
    last_err = None
    for attempt in range(3):
        try:
            t0 = time.perf_counter()
            res = m.add(text, user_id="bench_user", infer=infer, metadata=metadata)
            return res, (time.perf_counter() - t0) * 1000.0
        except Exception as e:
            last_err = e
            if attempt < 2:
                retries += 1
                print(f"  [Mem0] transient error on add ({e}); retrying ({retries})...", file=sys.stderr, flush=True)
                time.sleep(1)
    raise last_err

# 1. Add conversations (infer=True)
add_latencies = []
add_extracted_count = 0
for idx, msg in enumerate(cfg["conversations"]):
    print(f"  [Mem0] conv {idx+1}/{len(cfg['conversations'])}...", file=sys.stderr, flush=True)
    res, dt = mem0_add_with_retry(msg, True, {"turn": idx + 1})
    add_latencies.append(round(dt, 1))
    add_extracted_count += len(res.get("results", []))

# 2. File ingestion: 3 chunks infer=False
print("  [Mem0] ingesting README.md chunks (3 chunks, infer=false)...", file=sys.stderr, flush=True)
file_raw_latencies = []
for idx, chunk in enumerate(cfg["readme_chunks"]):
    _, dt = mem0_add_with_retry(chunk, False, {"source": "README.md", "chunk": idx + 1})
    file_raw_latencies.append(round(dt, 1))

# 3. Search 6 queries
print("  [Mem0] running 6 semantic search queries + CRUD...", file=sys.stderr, flush=True)
search_results = []
for label, q in cfg["queries"]:
    t0 = time.perf_counter()
    res = m.search(q, filters={"user_id": "bench_user"}, limit=3)
    dt = (time.perf_counter() - t0) * 1000.0
    items = res.get("results", [])
    top1_text = items[0].get("memory", "") if items else ""
    top1_score = round(float(items[0].get("score", 0.0)), 4) if items else 0.0
    search_results.append({
        "label": label,
        "query": q,
        "latency_ms": round(dt, 1),
        "count": len(items),
        "top1_score": top1_score,
        "top1_text": top1_text[:140],
    })

# 4. CRUD
t0 = time.perf_counter()
all_res = m.get_all(filters={"user_id": "bench_user"}, limit=100)
get_all_ms = round((time.perf_counter() - t0) * 1000.0, 1)
all_items = all_res.get("results", [])
target_id = all_items[0]["id"]

t0 = time.perf_counter()
m.get(target_id)
get_one_ms = round((time.perf_counter() - t0) * 1000.0, 1)

t0 = time.perf_counter()
m.update(target_id, "Budi is a principal systems engineer in Jakarta building Mora compilers.")
update_ms = round((time.perf_counter() - t0) * 1000.0, 1)

t0 = time.perf_counter()
m.history(target_id)
history_ms = round((time.perf_counter() - t0) * 1000.0, 1)

t0 = time.perf_counter()
m.delete(target_id)
delete_ms = round((time.perf_counter() - t0) * 1000.0, 1)

peak_mem = read_mem()

out = {
    "init_only_ms": round(init_ms, 1),
    "idle_rss_mb": round(idle_mem["VmRSS"] / 1024.0, 2),
    "peak_rss_mb": round(max(peak_mem["VmHWM"], peak_mem["VmRSS"]) / 1024.0, 2),
    "retries": retries,
    "total_stored_before_delete": len(all_items),
    "add_conv_latencies_ms": add_latencies,
    "add_conv_total_ms": round(sum(add_latencies), 1),
    "add_conv_avg_ms": round(sum(add_latencies) / len(add_latencies), 1),
    "add_extracted_count": add_extracted_count,
    "file_raw_latencies_ms": file_raw_latencies,
    "file_raw_total_ms": round(sum(file_raw_latencies), 1),
    "search_results": search_results,
    "search_avg_ms": round(sum(x["latency_ms"] for x in search_results) / len(search_results), 1),
    "crud": {
        "get_all_ms": get_all_ms,
        "get_one_ms": get_one_ms,
        "update_ms": update_ms,
        "history_ms": history_ms,
        "delete_ms": delete_ms,
    },
}
print(json.dumps(out))
'''
    payload = {
        "work_dir": work_dir,
        "base_url": base_url,
        "llm_model": llm_model,
        "embed_model": embed_model,
        "embed_dims": embed_dims,
        "conversations": CONVERSATIONS,
        "readme_chunks": readme_chunks,
        "queries": QUERIES,
    }
    env = os.environ.copy()
    env["MEM0_DIR"] = work_dir
    env["HOME"] = work_dir
    env["MEM0_TELEMETRY"] = "false"

    t_proc0 = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, "-c", worker_code],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        env=env,
        timeout=900,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Mem0 worker failed ({proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")

    # Find last JSON line in stdout
    lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
    res = json.loads(lines[-1])
    res["startup_ms"] = res["init_only_ms"]
    res["disk_kb"] = round(dir_size_bytes(work_dir) / 1024.0, 1)
    # Note: total subprocess runtime includes import + init + all API calls
    _ = t_proc0
    return res


def main():
    api_key = os.environ.get("BENCH_API_KEY", "").strip()
    if not api_key:
        print("ERROR: BENCH_API_KEY environment variable is required.", file=sys.stderr)
        sys.exit(1)

    base_url = os.environ.get("BENCH_BASE_URL", "").strip()
    if not base_url:
        print("ERROR: BENCH_BASE_URL environment variable is required.", file=sys.stderr)
        sys.exit(1)
    llm_model = os.environ.get("BENCH_LLM_MODEL", "gpt-4o-mini").strip()
    embed_model = os.environ.get("BENCH_EMBED_MODEL", "text-embedding-3-large").strip()
    embed_dims = int(os.environ.get("BENCH_EMBED_DIMS", "3072").strip())

    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    memora_bin = os.path.join(repo_root, "memora")
    readme_path = os.path.join(repo_root, "README.md")
    if not os.path.exists(memora_bin):
        print(f"ERROR: Memora binary not found at {memora_bin}. Build with `mora build --native -o memora`.", file=sys.stderr)
        sys.exit(1)

    readme_chunks = load_readme_chunks(readme_path)

    tmp_root = tempfile.mkdtemp(prefix="bench_real_api_")
    memora_dir = os.path.join(tmp_root, "memora")
    mem0_dir = os.path.join(tmp_root, "mem0")
    os.makedirs(memora_dir, exist_ok=True)
    os.makedirs(mem0_dir, exist_ok=True)

    try:
        print("Running real-API benchmark")
        print(f"LLM: {llm_model} | Embedder: {embed_model} ({embed_dims} dims)")
        print("1/2 Benchmarking Memora (native binary)...")
        memora_res = bench_memora(memora_bin, memora_dir, base_url, api_key, llm_model, embed_model, readme_chunks)

        print("2/2 Benchmarking Mem0 (Python SDK + Qdrant local)...")
        mem0_res = bench_mem0(mem0_dir, base_url, api_key, llm_model, embed_model, embed_dims, readme_chunks)

        report = {
            "config": {
                "llm_model": llm_model,
                "embed_model": embed_model,
                "embed_dims": embed_dims,
            },
            "memora": memora_res,
            "mem0": mem0_res,
        }

        out_path = "/tmp/real_api_compare_results.json"
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        print("\n=== HEAD-TO-HEAD REAL API BENCHMARK ===")
        print("| Metric | Memora (`v1.0.0` Native) | Mem0 (Python SDK + Qdrant) |")
        print("|---|---|---|")
        print(f"| Startup / Init Time | {memora_res['startup_ms']} ms | {mem0_res['startup_ms']} ms |")
        print(f"| Idle RAM (`VmRSS`) | {memora_res['idle_rss_mb']} MB | {mem0_res['idle_rss_mb']} MB |")
        print(f"| Peak RAM (`VmHWM`) | {memora_res['peak_rss_mb']} MB | {mem0_res['peak_rss_mb']} MB |")
        print(f"| Storage Disk Size | {memora_res['disk_kb']} KB | {mem0_res['disk_kb']} KB |")
        print(f"| Add {len(CONVERSATIONS)} Convs (infer=true) Total | {memora_res['add_conv_total_ms']} ms (avg {memora_res['add_conv_avg_ms']} ms) | {mem0_res['add_conv_total_ms']} ms (avg {mem0_res['add_conv_avg_ms']} ms) |")
        print(f"| Extracted Facts Count ({len(CONVERSATIONS)} convs) | {memora_res['add_extracted_count']} | {mem0_res['add_extracted_count']} |")
        print(f"| File Ingest 3 Chunks (infer=false) | {memora_res['file_raw_total_ms']} ms | {mem0_res['file_raw_total_ms']} ms |")
        print(f"| Search Avg (6 queries) | {memora_res['search_avg_ms']} ms | {mem0_res['search_avg_ms']} ms |")
        print(f"| CRUD `get_all` | {memora_res['crud']['get_all_ms']} ms | {mem0_res['crud']['get_all_ms']} ms |")
        print(f"| CRUD `get` | {memora_res['crud']['get_one_ms']} ms | {mem0_res['crud']['get_one_ms']} ms |")
        print(f"| CRUD `update` (re-embed) | {memora_res['crud']['update_ms']} ms | {mem0_res['crud']['update_ms']} ms |")
        print(f"| CRUD `history` | {memora_res['crud']['history_ms']} ms | {mem0_res['crud']['history_ms']} ms |")
        print(f"| CRUD `delete` | {memora_res['crud']['delete_ms']} ms | {mem0_res['crud']['delete_ms']} ms |")

        print("\n=== SEARCH QUALITY & LATENCY (6 QUERIES) ===")
        for mr, m0 in zip(memora_res["search_results"], mem0_res["search_results"]):
            print(f"\n[{mr['label']}] Query: {mr['query']}")
            print(f"  Memora ({mr['latency_ms']} ms, score={mr['top1_score']}, hits={mr['count']}): {mr['top1_text']}")
            print(f"  Mem0   ({m0['latency_ms']} ms, score={m0['top1_score']}, hits={m0['count']}): {m0['top1_text']}")

        print(f"\nSaved sanitized JSON report to {out_path}")
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    main()
