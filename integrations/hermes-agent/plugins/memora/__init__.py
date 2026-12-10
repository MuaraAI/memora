"""Memora memory provider plugin for Hermes Agent.

Registers an external ``MemoryProvider`` that talks to a Memora REST server
(``memora serve``, default ``http://127.0.0.1:8000``) using only the Python
standard library. Recall follows the provider contract: ``prefetch`` never
does network I/O (it returns the cache filled by ``queue_prefetch``), and
``sync_turn`` persists completed turns in a background thread.

Install: copy this directory to ``$HERMES_HOME/plugins/memora/`` and set
``memory.provider: memora`` in Hermes ``config.yaml`` (or run
``hermes memory setup`` and pick ``memora``).
"""

from __future__ import annotations

import json
import os
import threading
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

try:  # Real Hermes runtime
    from agent.memory_provider import MemoryProvider, spawn_context_thread
except Exception:  # pragma: no cover - isolated import fallback (tests, tooling)
    from abc import ABC

    class MemoryProvider(ABC):  # type: ignore[no-redef]
        @property
        def name(self) -> str:  # pragma: no cover
            raise NotImplementedError

        def is_available(self) -> bool:  # pragma: no cover
            return False

        def initialize(self, session_id: str, **kwargs: Any) -> None:
            pass

        def system_prompt_block(self) -> str:
            return ""

        def prefetch(self, query: str, *, session_id: str = "") -> str:
            return ""

        def queue_prefetch(self, query: str, *, session_id: str = "") -> None:
            pass

        def sync_turn(self, user_content: str, assistant_content: str, *, session_id: str = "", messages: Any = None, turn_author: Any = None) -> None:
            pass

        def get_tool_schemas(self) -> List[Dict[str, Any]]:
            return []

        def handle_tool_call(self, tool_name: str, args: Dict[str, Any], **kwargs: Any) -> str:
            raise NotImplementedError(tool_name)

        def shutdown(self) -> None:
            pass

        def on_session_end(self, messages: List[Dict[str, Any]]) -> None:
            pass

    def spawn_context_thread(target, *, name="memora", daemon=True, args=(), kwargs=None):  # type: ignore[misc]
        thread = threading.Thread(target=target, name=name, daemon=daemon, args=args, kwargs=kwargs or {})
        thread.start()
        return thread


DEFAULT_BASE_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT_S = 10
CAPTURE_TIMEOUT_S = 15
RECALL_LIMIT = 5
RECALL_THRESHOLD = 0.25


def _env(key: str, default: str = "") -> str:
    return (os.environ.get(key) or default).strip()


class MemoraProvider(MemoryProvider):
    """Hermes memory provider backed by a Memora REST server."""

    def __init__(self) -> None:
        self._session_id = ""
        self._hermes_home = ""
        self._writes_enabled = True
        self._cache: Dict[str, str] = {}
        self._threads: List[threading.Thread] = []
        self._lock = threading.Lock()

    # -- config ------------------------------------------------------------

    def _file_config(self) -> Dict[str, Any]:
        candidates = []
        if self._hermes_home:
            candidates.append(Path(self._hermes_home) / "memora.json")
        hermes_home_env = _env("HERMES_HOME")
        if hermes_home_env:
            candidates.append(Path(hermes_home_env) / "memora.json")
        for path in candidates:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except Exception:
                continue
        return {}

    def _base_url(self) -> str:
        return (
            _env("MEMORA_URL")
            or str(self._file_config().get("base_url") or "").strip()
            or DEFAULT_BASE_URL
        ).rstrip("/")

    def _api_key(self) -> str:
        return _env("MEMORA_API_KEY")

    def _user_id(self) -> str:
        return _env("MEMORA_USER_ID") or str(self._file_config().get("user_id") or "").strip() or "default"

    def _agent_id(self) -> str:
        return _env("MEMORA_AGENT_ID") or "hermes"

    # -- REST client (fail-open: errors become None/empty) ------------------

    def _request(self, method: str, path: str, payload: Any = None, timeout: float = REQUEST_TIMEOUT_S) -> Any:
        url = self._base_url() + path
        data = None
        headers = {"Accept": "application/json"}
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        api_key = self._api_key()
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                return json.loads(body) if body.strip() else {}
        except Exception:
            return None

    def _search(self, query: str, limit: int = RECALL_LIMIT) -> List[Dict[str, Any]]:
        result = self._request(
            "POST",
            "/search",
            {
                "query": query,
                "user_id": self._user_id(),
                "agent_id": self._agent_id(),
                "limit": int(limit),
                "threshold": RECALL_THRESHOLD,
            },
        )
        if isinstance(result, dict) and isinstance(result.get("results"), list):
            return [r for r in result["results"] if isinstance(r, dict)]
        return []

    @staticmethod
    def _format_recall(items: List[Dict[str, Any]]) -> str:
        lines = ["[Memora Recalled Context]"]
        for item in items:
            text = str(item.get("memory") or "").strip()
            if text:
                lines.append(f"- {text}")
        return "\n".join(lines) if len(lines) > 1 else ""

    def _spawn(self, target, name: str) -> None:
        # Hermes' spawn_context_thread returns an UNSTARTED thread bound to
        # the caller's contextvars; the fallback shim returns a started one,
        # so guard with is_alive()/ident checks via start attempt below.
        thread = spawn_context_thread(target, name=name, daemon=True)
        with self._lock:
            self._threads.append(thread)
        if thread.ident is None:
            thread.start()

    # -- MemoryProvider lifecycle ------------------------------------------

    @property
    def name(self) -> str:
        return "memora"

    def is_available(self) -> bool:
        # Config-only check (no network), per the provider contract.
        if _env("MEMORA_DISABLE_PROVIDER"):
            return False
        return bool(self._base_url())

    def initialize(self, session_id: str, **kwargs: Any) -> None:
        self._session_id = session_id or ""
        self._hermes_home = str(kwargs.get("hermes_home") or "")
        agent_context = str(kwargs.get("agent_context") or "primary")
        self._writes_enabled = agent_context == "primary"

    def system_prompt_block(self) -> str:
        return (
            "[Memora] Persistent memory is active via a Memora server. "
            "Relevant memories are injected automatically before each turn. "
            "Use memora_search/memora_add/memora_list for explicit memory operations."
        )

    def prefetch(self, query: str, *, session_id: str = "") -> str:
        # Fast path: cache only, never network.
        key = session_id or self._session_id
        with self._lock:
            return self._cache.pop(key, "")

    def queue_prefetch(self, query: str, *, session_id: str = "") -> None:
        if len((query or "").strip()) < 4:
            return
        key = session_id or self._session_id

        def _run() -> None:
            items = self._search(query)
            text = self._format_recall(items)
            with self._lock:
                self._cache[key] = text

        self._spawn(_run, name="memora-prefetch")

    def sync_turn(self, user_content: str, assistant_content: str, *, session_id: str = "", messages: Any = None, turn_author: Any = None) -> None:
        if not self._writes_enabled:
            return
        user_text = (user_content or "").strip()
        assistant_text = (assistant_content or "").strip()
        if not user_text and not assistant_text:
            return
        turn_messages: List[Dict[str, str]] = []
        if user_text:
            turn_messages.append({"role": "user", "content": user_text})
        if assistant_text:
            turn_messages.append({"role": "assistant", "content": assistant_text})
        run_id = session_id or self._session_id

        def _run() -> None:
            self._request(
                "POST",
                "/memories",
                {
                    "messages": turn_messages,
                    "user_id": self._user_id(),
                    "agent_id": self._agent_id(),
                    "run_id": run_id or None,
                    "infer": True,
                },
                timeout=CAPTURE_TIMEOUT_S,
            )

        self._spawn(_run, name="memora-sync")

    def get_tool_schemas(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": "memora_search",
                "description": "Search persistent Memora memory semantically for the current user.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Search query"},
                        "limit": {"type": "integer", "description": "Max results (default 10)", "default": 10},
                    },
                    "required": ["query"],
                },
            },
            {
                "name": "memora_add",
                "description": "Store text in persistent Memora memory (fact extraction enabled).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "text": {"type": "string", "description": "Text to remember"},
                    },
                    "required": ["text"],
                },
            },
            {
                "name": "memora_list",
                "description": "List memories stored for the current user.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "limit": {"type": "integer", "description": "Max entries (default 100)", "default": 100},
                    },
                },
            },
        ]

    def handle_tool_call(self, tool_name: str, args: Dict[str, Any], **kwargs: Any) -> str:
        args = args or {}
        try:
            if tool_name == "memora_search":
                query = str(args.get("query") or "").strip()
                if not query:
                    return json.dumps({"results": []})
                return json.dumps({"results": self._search(query, int(args.get("limit") or 10))})
            if tool_name == "memora_add":
                text = str(args.get("text") or "").strip()
                if not text:
                    return json.dumps({"results": []})
                result = self._request(
                    "POST",
                    "/memories",
                    {
                        "messages": [{"role": "user", "content": text}],
                        "user_id": self._user_id(),
                        "agent_id": self._agent_id(),
                        "infer": True,
                    },
                    timeout=CAPTURE_TIMEOUT_S,
                )
                return json.dumps(result or {"results": []})
            if tool_name == "memora_list":
                limit = int(args.get("limit") or 100)
                query = urllib.parse.urlencode(
                    {"user_id": self._user_id(), "agent_id": self._agent_id(), "limit": limit}
                )
                result = self._request("GET", f"/memories?{query}")
                return json.dumps(result or {"results": []})
        except Exception as exc:  # fail-open with a JSON error payload
            return json.dumps({"error": f"memora tool call failed: {exc}"})
        return json.dumps({"error": f"unknown memora tool: {tool_name}"})

    def on_session_end(self, messages: List[Dict[str, Any]]) -> None:
        self._join_threads(timeout=5.0)

    def shutdown(self) -> None:
        self._join_threads(timeout=5.0)

    def _join_threads(self, timeout: float) -> None:
        with self._lock:
            threads = list(self._threads)
            self._threads.clear()
        for thread in threads:
            if thread.ident is not None:
                thread.join(timeout=timeout)

    # -- Hermes memory setup -------------------------------------------------

    def get_config_schema(self) -> List[Dict[str, Any]]:
        return [
            {
                "key": "base_url",
                "description": "Memora REST base URL (memora serve)",
                "default": DEFAULT_BASE_URL,
            },
            {
                "key": "user_id",
                "description": "Memory scope user id",
                "default": "default",
            },
            {
                "key": "api_key",
                "description": "Memora API key (only if MEMORA_API_KEY auth is enabled on the server)",
                "secret": True,
                "required": False,
                "env_var": "MEMORA_API_KEY",
            },
        ]

    def save_config(self, values: Dict[str, Any], hermes_home: str) -> None:
        # Non-secret config only; api_key is handled via env by Hermes setup.
        clean = {k: v for k, v in (values or {}).items() if k != "api_key"}
        if not clean or not hermes_home:
            return
        try:
            path = Path(hermes_home) / "memora.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(clean, indent=2) + "\n", encoding="utf-8")
        except Exception:
            pass


def register(ctx) -> None:
    """Called by the Hermes memory plugin discovery system."""
    ctx.register_memory_provider(MemoraProvider())
