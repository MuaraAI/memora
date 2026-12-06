#!/usr/bin/env python3
"""Head-to-head local SQLite + cosine + filter + rerank + graph benchmark for Mem0 Python reference."""

import hashlib
import importlib.util
import json
import math
import os
import resource
import sqlite3
import time
import uuid


def load_mem0_sqlite_manager():
    storage_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "mem0", "mem0", "memory", "storage.py")
    )
    if os.path.exists(storage_path):
        spec = importlib.util.spec_from_file_location("mem0_storage", storage_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.SQLiteManager, "mem0.memory.storage.SQLiteManager"
    return None, "fallback"


def make_vec(i: int):
    v = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
    if i % 3 == 0:
        v[0] = 1.0
    elif i % 3 == 1:
        v[1] = 1.0
    else:
        v[2] = 1.0
    return v


def cosine_sim(a, b):
    dot = 0.0
    na = 0.0
    nb = 0.0
    for x, y in zip(a, b):
        dot += x * y
        na += x * x
        nb += y * y
    denom = math.sqrt(na) * math.sqrt(nb)
    return dot / denom if denom > 0.0 else 0.0


def main():
    SQLiteManager, impl_name = load_mem0_sqlite_manager()
    db_path = f"/tmp/mem0_py_bench_{uuid.uuid4().hex[:8]}.db"

    try:
        conn = sqlite3.connect(db_path)
        conn.execute(
            "CREATE TABLE IF NOT EXISTS memories ("
            "id TEXT PRIMARY KEY, memory TEXT NOT NULL, hash TEXT NOT NULL, "
            "embedding_json TEXT NOT NULL, user_id TEXT NOT NULL, agent_id TEXT NOT NULL, "
            "run_id TEXT NOT NULL, metadata_json TEXT NOT NULL, created_at TEXT NOT NULL, "
            "updated_at TEXT NOT NULL, expiration_date TEXT NOT NULL)"
        )
        conn.execute("CREATE INDEX IF NOT EXISTS idx_memories_user ON memories(user_id)")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS graph_relations ("
            "id TEXT PRIMARY KEY, source TEXT NOT NULL, relationship TEXT NOT NULL, "
            "destination TEXT NOT NULL, user_id TEXT NOT NULL, created_at TEXT NOT NULL)"
        )
        conn.commit()

        hist = SQLiteManager(db_path) if SQLiteManager is not None else None
        n = 500
        qvec = [1.0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]

        t0 = time.perf_counter()
        for i in range(n):
            mid = f"m_{i}"
            topic = "food" if i % 2 == 0 else "work"
            meta_json = json.dumps({"topic": topic, "priority": str(i % 20)})
            txt = f"Memory item number {i} {topic}"
            h = hashlib.sha256(txt.encode()).hexdigest()
            emb_json = json.dumps(make_vec(i))
            conn.execute(
                "INSERT OR REPLACE INTO memories VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (mid, txt, h, emb_json, "bench_user", "", "", meta_json, "2026-12-07T00:00:00Z", "2026-12-07T00:00:00Z", ""),
            )
            conn.commit()
            if hist is not None:
                hist.add_history(
                    mid, None, txt, "ADD",
                    created_at="2026-12-07T00:00:00Z",
                    updated_at="2026-12-07T00:00:00Z",
                    is_deleted=0, actor_id="bench_user", role="user",
                )
        t1 = time.perf_counter()

        rows = conn.execute(
            "SELECT id, memory, embedding_json, metadata_json FROM memories WHERE user_id = ?",
            ("bench_user",),
        ).fetchall()
        scored = []
        for mid, mem_txt, emb_json, _ in rows:
            sc = cosine_sim(qvec, json.loads(emb_json))
            if sc >= 0.5:
                scored.append((sc, mid, mem_txt))
        scored.sort(reverse=True)
        hits = scored[:10]
        t2 = time.perf_counter()

        # Filtered search ($in:food,travel + $gt:10)
        f_scored = []
        for mid, mem_txt, emb_json, m_json in rows:
            m = json.loads(m_json)
            if m.get("topic") in ("food", "travel") and int(m.get("priority", "0")) > 10:
                sc = cosine_sim(qvec, json.loads(emb_json))
                if sc >= 0.5:
                    f_scored.append((sc, mid, mem_txt))
        f_scored.sort(reverse=True)
        _ = f_scored[:10]
        t3 = time.perf_counter()

        # Lexical rerank on top-30 candidates
        cand = []
        for mid, mem_txt, emb_json, _ in rows:
            cand.append((cosine_sim(qvec, json.loads(emb_json)), mid, mem_txt))
        cand.sort(reverse=True)
        cand = cand[:30]
        q_toks = ["food", "number", "42"]
        reranked = []
        for sc, mid, mem_txt in cand:
            low = mem_txt.lower()
            ov = sum(1 for tk in q_toks if tk in low) / len(q_toks)
            reranked.append((0.7 * sc + 0.3 * ov, mid, mem_txt))
        reranked.sort(reverse=True)
        _ = reranked[:10]
        t4 = time.perf_counter()

        # 100 graph relation inserts + 1-hop search
        for g in range(100):
            src = f"entity_{g % 25}"
            dst = f"entity_{(g + 1) % 25}"
            rid = hashlib.sha256(f"{src}|RELATES_TO|{dst}".encode()).hexdigest()
            conn.execute(
                "INSERT OR REPLACE INTO graph_relations VALUES (?, ?, ?, ?, ?, ?)",
                (rid, src, "RELATES_TO", dst, "bench_user", "2026-12-07T00:00:00Z"),
            )
            conn.commit()
        g_rows = conn.execute(
            "SELECT id, source, relationship, destination FROM graph_relations WHERE user_id = ?",
            ("bench_user",),
        ).fetchall()
        seeds = set()
        g_hits = []
        for rid, src, rel, dst in g_rows:
            if "entity_0" in f"{src} {rel} {dst}":
                g_hits.append(rid)
                seeds.add(src)
                seeds.add(dst)
        for rid, src, rel, dst in g_rows:
            if rid not in g_hits and (src in seeds or dst in seeds):
                g_hits.append(rid)
        t5 = time.perf_counter()

        for i in range(50):
            mid = f"m_{i}"
            conn.execute(
                "UPDATE memories SET memory = ?, hash = ?, embedding_json = ?, updated_at = ? WHERE id = ?",
                (f"Updated {i}", "h", json.dumps(make_vec(i + 1)), "2026-12-07T00:01:00Z", mid),
            )
            conn.commit()
        t6 = time.perf_counter()

        conn.execute("DELETE FROM memories WHERE user_id = ?", ("bench_user",))
        conn.execute("DELETE FROM graph_relations WHERE user_id = ?", ("bench_user",))
        conn.commit()
        t7 = time.perf_counter()

        if hist is not None:
            hist.close()
        conn.close()

        rss_kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        out = {
            "impl": impl_name,
            "count": n,
            "insert_ms": round((t1 - t0) * 1000),
            "search_ms": round((t2 - t1) * 1000),
            "filter_ms": round((t3 - t2) * 1000),
            "rerank_ms": round((t4 - t3) * 1000),
            "graph_ms": round((t5 - t4) * 1000),
            "update_ms": round((t6 - t5) * 1000),
            "delete_ms": round((t7 - t6) * 1000),
            "hits": len(hits),
            "peak_rss_kb": rss_kb,
        }
        print(json.dumps(out))
    finally:
        for ext in ("", "-wal", "-shm"):
            p = db_path + ext
            if os.path.exists(p):
                os.remove(p)


if __name__ == "__main__":
    main()
