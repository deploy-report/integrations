"""Minimal client for DEPLOY's public MCP endpoint (JSON-RPC over HTTP, no key)."""

from __future__ import annotations

import itertools
from typing import Any, Dict, Optional

import httpx

DEFAULT_ENDPOINT = "https://registry.deploy.report/mcp"
_ids = itertools.count(1)


class DeployError(RuntimeError):
    """Raised when DEPLOY returns an error instead of an answer."""


class DeployClient:
    """Calls DEPLOY's MCP tools and returns their text answer."""

    def __init__(self, endpoint: str = DEFAULT_ENDPOINT, timeout: float = 30.0, user_agent: Optional[str] = None) -> None:
        self.endpoint = endpoint
        self.timeout = timeout
        self.headers = {
            "content-type": "application/json",
            "accept": "application/json, text/event-stream",
            "user-agent": user_agent or "langchain-deploy/0.1.0",
        }

    def _payload(self, tool: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        args = {k: v for k, v in arguments.items() if v is not None}
        return {"jsonrpc": "2.0", "id": next(_ids), "method": "tools/call", "params": {"name": tool, "arguments": args}}

    @staticmethod
    def _text(body: Dict[str, Any]) -> str:
        if "error" in body:
            raise DeployError(str(body["error"].get("message", body["error"])))
        result = body.get("result") or {}
        text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text").strip()
        if result.get("isError"):
            raise DeployError(text or "DEPLOY returned an error")
        return text

    def call(self, tool: str, arguments: Dict[str, Any]) -> str:
        r = httpx.post(self.endpoint, json=self._payload(tool, arguments), headers=self.headers, timeout=self.timeout)
        r.raise_for_status()
        return self._text(r.json())

    async def acall(self, tool: str, arguments: Dict[str, Any]) -> str:
        async with httpx.AsyncClient(timeout=self.timeout) as c:
            r = await c.post(self.endpoint, json=self._payload(tool, arguments), headers=self.headers)
        r.raise_for_status()
        return self._text(r.json())
