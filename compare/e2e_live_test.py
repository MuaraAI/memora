#!/usr/bin/env python3
"""Live E2E test for Memora native binary: REST API + MCP stdio server."""

import http.server
import json
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class MockOpenAiHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8")
        req = json.loads(body) if body else {}

        if self.path.endswith("/chat/completions"):
            msgs = req.get("messages", [])
            sys_prompt = msgs[0].get("content", "") if msgs else ""
            if "Knowledge Graph Extractor" in sys_prompt:
                content = json.dumps({
                    "relations": [
                        {
                            "source": "alice",
                            "source_type": "person",
                            "relationship": "LIKES",
                            "destination": "nasi goreng",
                            "destination_type": "food",
                        }
                    ]
                })
            elif "Organizer" in sys_prompt:
                content = json.dumps({"facts": ["Likes nasi goreng", "Builds compilers in Mora"]})
            else:
                content = json.dumps({
                    "memory": [
                        {"id": "0", "text": "Likes nasi goreng", "event": "ADD"},
                        {"id": "1", "text": "Builds compilers in Mora", "event": "ADD"},
                    ]
                })
            resp = {"choices": [{"message": {"role": "assistant", "content": content}}]}
            out = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)
            return

        if self.path.endswith("/embeddings"):
            raw_input = req.get("input", "")
            inputs = raw_input if isinstance(raw_input, list) else [raw_input]
            data_items = []
            for item in inputs:
                txt = str(item).lower()
                v = [0.1, 0.1, 0.1, 0.1]
                if "nasi" in txt or "food" in txt:
                    v[0] = 1.0
                if "mora" in txt or "compiler" in txt:
                    v[1] = 1.0
                data_items.append({"embedding": v})
            resp = {"data": data_items}
            out = json.dumps(resp).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(out)))
            self.end_headers()
            self.wfile.write(out)
            return

        self.send_response(404)
        self.end_headers()


def http_call(url: str, method: str = "GET", body=None, token: str = ""):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8")
        return e.code, json.loads(raw) if raw else {}


def wait_for_health(base_url: str):
    for _ in range(50):
        try:
            st, data = http_call(f"{base_url}/health")
            if st == 200 and data.get("status") == "ok":
                return
        except Exception:
            pass
        time.sleep(0.1)
    raise RuntimeError("Memora REST server did not become healthy in time")


def run_rest_e2e(memora_bin: str, mock_url: str, db_path: str):
    port = find_free_port()
    addr = f"127.0.0.1:{port}"
    base_url = f"http://{addr}"

    env = os.environ.copy()
    env["MEMORA_LLM_BASE_URL"] = mock_url
    env["MEMORA_EMBED_BASE_URL"] = mock_url
    env["MEMORA_LLM_API_KEY"] = "mock-key"
    env["MEMORA_EMBED_API_KEY"] = "mock-key"
    env["MEMORA_DB_PATH"] = db_path
    env["MEMORA_API_KEY"] = "e2e-secret"
    env["MEMORA_LANG"] = "en"
    env["MEMORA_ENABLE_GRAPH"] = "true"
    env["MEMORA_ENABLE_RERANK"] = "true"

    proc = subprocess.Popen(
        [memora_bin, "serve", "--addr", addr],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        wait_for_health(base_url)

        # 0. Built-in Web Dashboard (v0.3)
        with urllib.request.urlopen(f"{base_url}/dashboard", timeout=5) as dr:
            dash_html = dr.read().decode("utf-8")
            assert dr.status == 200 and "Memora Dashboard" in dash_html

        # 1. Auth check
        st, _ = http_call(f"{base_url}/memories?user_id=alice")
        assert st == 401, f"Expected 401 without auth, got {st}"

        # 2. POST /memories (infer=true via mock OpenAI)
        st, added = http_call(
            f"{base_url}/memories",
            method="POST",
            body={
                "messages": [{"role": "user", "content": "I like nasi goreng and build compilers in Mora"}],
                "user_id": "alice",
            },
            token="e2e-secret",
        )
        assert st == 200, f"POST /memories failed: {st} {added}"
        assert len(added["results"]) == 2, f"Expected 2 facts, got {added}"
        mid = added["results"][0]["id"]

        # 3. GET /memories
        st, listed = http_call(f"{base_url}/memories?user_id=alice", token="e2e-secret")
        assert st == 200 and len(listed["results"]) == 2

        # 4. GET /memories/{id}
        st, single = http_call(f"{base_url}/memories/{mid}", token="e2e-secret")
        assert st == 200 and single["id"] == mid

        # 5. POST /search
        st, searched = http_call(
            f"{base_url}/search",
            method="POST",
            body={"query": "food nasi", "user_id": "alice", "limit": 5},
            token="e2e-secret",
        )
        assert st == 200 and len(searched["results"]) >= 1
        assert searched["results"][0]["memory"] == "Likes nasi goreng"

        # 6. PUT /memories/{id}
        st, updated = http_call(
            f"{base_url}/memories/{mid}",
            method="PUT",
            body={"data": "Loves nasi goreng pedas"},
            token="e2e-secret",
        )
        assert st == 200 and updated["memory"] == "Loves nasi goreng pedas"

        # 7. GET /memories/{id}/history
        st, hist = http_call(f"{base_url}/memories/{mid}/history", token="e2e-secret")
        assert st == 200 and len(hist["results"]) == 2

        # 7b. GET /graph & POST /graph/search (v0.2)
        st, g_list = http_call(f"{base_url}/graph?user_id=alice", token="e2e-secret")
        assert st == 200 and len(g_list["relations"]) >= 1, g_list
        st, g_search = http_call(
            f"{base_url}/graph/search",
            method="POST",
            body={"query": "nasi goreng", "user_id": "alice", "limit": 10},
            token="e2e-secret",
        )
        assert st == 200 and len(g_search["relations"]) >= 1, g_search

        # 8. POST /configure -> switch lang to "id" & GET /configure redaction
        st, cfg_upd = http_call(
            f"{base_url}/configure",
            method="POST",
            body={"lang": "id"},
            token="e2e-secret",
        )
        assert st == 200 and "Konfigurasi" in cfg_upd["message"], cfg_upd

        st, cfg_get = http_call(f"{base_url}/configure", token="e2e-secret")
        assert st == 200 and cfg_get["lang"] == "id"
        assert cfg_get["llm"]["api_key"] == "***"
        assert cfg_get["api_key"] == "***"

        # 9. DELETE /memories/{id} (Indonesian localized response!)
        st, deleted = http_call(f"{base_url}/memories/{mid}", method="DELETE", token="e2e-secret")
        assert st == 200 and deleted["message"] == "Memori berhasil dihapus", deleted

        # 10. DELETE /memories?user_id=alice & POST /reset
        st, del_all = http_call(f"{base_url}/memories?user_id=alice", method="DELETE", token="e2e-secret")
        assert st == 200
        st, rst = http_call(f"{base_url}/reset", method="POST", token="e2e-secret")
        assert st == 200

        print("REST E2E: PASS (all 12 endpoints + auth + i18n verified live)")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


def mcp_send(proc, obj):
    line = json.dumps(obj) + "\n"
    proc.stdin.write(line.encode("utf-8"))
    proc.stdin.flush()


def mcp_recv(proc):
    line = proc.stdout.readline().decode("utf-8").strip()
    if not line:
        raise RuntimeError("MCP server closed stdout unexpectedly")
    return json.loads(line)


def run_mcp_e2e(memora_bin: str, mock_url: str, db_path: str):
    env = os.environ.copy()
    env["MEMORA_LLM_BASE_URL"] = mock_url
    env["MEMORA_EMBED_BASE_URL"] = mock_url
    env["MEMORA_LLM_API_KEY"] = "mock-key"
    env["MEMORA_EMBED_API_KEY"] = "mock-key"
    env["MEMORA_DB_PATH"] = db_path
    env["MEMORA_LANG"] = "en"

    proc = subprocess.Popen(
        [memora_bin, "mcp"],
        env=env,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        mcp_send(proc, {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "e2e", "version": "1.0"}},
        })
        init_resp = mcp_recv(proc)
        assert init_resp["result"]["serverInfo"]["name"] == "memora", init_resp

        mcp_send(proc, {"jsonrpc": "2.0", "method": "notifications/initialized"})
        mcp_send(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        tools_resp = mcp_recv(proc)
        names = {t["name"] for t in tools_resp["result"]["tools"]}
        expected = {"add_memory", "search_memories", "get_all_memories", "update_memory", "delete_memory", "memory_history", "search_graph"}
        assert expected.issubset(names), f"Missing MCP tools: {expected - names}"

        mcp_send(proc, {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "add_memory",
                "arguments": {"text": "MCP stored memory", "user_id": "mcp_user", "infer": False},
            },
        })
        add_resp = mcp_recv(proc)
        assert "MCP stored memory" in json.dumps(add_resp), add_resp

        mcp_send(proc, {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "get_all_memories", "arguments": {"user_id": "mcp_user"}},
        })
        list_resp = mcp_recv(proc)
        assert "MCP stored memory" in json.dumps(list_resp), list_resp

        print("MCP stdio E2E: PASS (initialize + 6 tools + add_memory + get_all_memories verified live)")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    memora_bin = os.path.join(root, "memora")
    if not os.path.exists(memora_bin):
        print("Error: ./memora native binary not found. Run `mora build --native -o memora` first.", file=sys.stderr)
        sys.exit(1)

    mock_port = find_free_port()
    mock_server = http.server.ThreadingHTTPServer(("127.0.0.1", mock_port), MockOpenAiHandler)
    t = threading.Thread(target=mock_server.serve_forever, daemon=True)
    t.start()
    mock_url = f"http://127.0.0.1:{mock_port}/v1"

    rest_db = f"/tmp/memora_e2e_rest_{uuid.uuid4().hex[:8]}.db"
    mcp_db = f"/tmp/memora_e2e_mcp_{uuid.uuid4().hex[:8]}.db"
    try:
        run_rest_e2e(memora_bin, mock_url, rest_db)
        run_mcp_e2e(memora_bin, mock_url, mcp_db)
    finally:
        mock_server.shutdown()
        mock_server.server_close()
        for base in (rest_db, mcp_db):
            for ext in ("", "-wal", "-shm"):
                p = base + ext
                if os.path.exists(p):
                    os.remove(p)


if __name__ == "__main__":
    main()
