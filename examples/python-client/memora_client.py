"""Zero-dependency Python client for Memora (Mem0-compatible REST API)."""
import json
import urllib.request
from typing import Any, Dict, List, Optional


class MemoraClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8000", api_key: str = "") -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def _req(self, method: str, path: str, body: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(f"{self.base_url}{path}", data=data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def add(self, messages: List[Dict[str, str]], **kwargs: Any) -> Dict[str, Any]:
        return self._req("POST", "/memories", {"messages": messages, **kwargs})

    def search(self, query: str, **kwargs: Any) -> Dict[str, Any]:
        return self._req("POST", "/search", {"query": query, **kwargs})

    def get_all(self, user_id: str, limit: int = 100) -> Dict[str, Any]:
        return self._req("GET", f"/memories?user_id={user_id}&limit={limit}")

    def update(self, memory_id: str, text: str) -> Dict[str, Any]:
        return self._req("PUT", f"/memories/{memory_id}", {"data": text})

    def delete(self, memory_id: str) -> Dict[str, Any]:
        return self._req("DELETE", f"/memories/{memory_id}")

    def batch_update(self, memories: List[Dict[str, str]]) -> Dict[str, Any]:
        return self._req("PUT", "/v1/batch", {"memories": memories})

    def batch_delete(self, memory_ids: List[str]) -> Dict[str, Any]:
        return self._req("DELETE", "/v1/batch", {"memories": [{"memory_id": m} for m in memory_ids]})

    def feedback(self, memory_id: str, feedback: str, reason: Optional[str] = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"memory_id": memory_id, "feedback": feedback}
        if reason:
            payload["feedback_reason"] = reason
        return self._req("POST", "/feedback", payload)

    def export(self, user_id: str, fmt: str = "json") -> Dict[str, Any]:
        return self._req("POST", "/exports", {"user_id": user_id, "format": fmt})

    def users(self) -> Dict[str, Any]:
        return self._req("GET", "/users")

    def summary(self) -> Dict[str, Any]:
        return self._req("GET", "/summary")


if __name__ == "__main__":
    client = MemoraClient()
    print(client.summary())
