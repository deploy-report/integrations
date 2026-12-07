"""DEPLOY tool spec: the public registry of Physical AI."""

from __future__ import annotations

import itertools
from typing import Any, Dict, Optional

import httpx
from llama_index.core.tools.tool_spec.base import BaseToolSpec

DEFAULT_ENDPOINT = "https://registry.deploy.report/mcp"
_ids = itertools.count(1)


class DeployToolSpec(BaseToolSpec):
    """Tools for DEPLOY, the public registry of Physical AI: robots, robotaxis, humanoids, drones,
    and the companies, chips and data centers behind them. Answers cite record URLs and sources."""

    spec_functions = ["deploy_ask", "deploy_get_record"]

    def __init__(self, endpoint: str = DEFAULT_ENDPOINT, timeout: float = 30.0) -> None:
        self.endpoint = endpoint
        self.timeout = timeout

    def _call(self, tool: str, arguments: Dict[str, Any]) -> str:
        args = {k: v for k, v in arguments.items() if v is not None}
        payload = {"jsonrpc": "2.0", "id": next(_ids), "method": "tools/call", "params": {"name": tool, "arguments": args}}
        headers = {"content-type": "application/json", "accept": "application/json, text/event-stream", "user-agent": "llama-index-tools-deploy/0.1.0"}
        r = httpx.post(self.endpoint, json=payload, headers=headers, timeout=self.timeout)
        r.raise_for_status()
        body = r.json()
        if "error" in body:
            raise RuntimeError(str(body["error"].get("message", body["error"])))
        result = body.get("result") or {}
        text = "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text").strip()
        if result.get("isError"):
            raise RuntimeError(text or "DEPLOY returned an error")
        return text

    def deploy_ask(self, question: str) -> str:
        """Answer a plain-language question about robots, robotaxis, humanoids, drones and the companies
        behind them: makers, models, deployments by city, incidents, regulations, prices and funding.
        The answer cites record URLs and sources, and says when the registry does not hold something.

        Args:
            question (str): The question, e.g. "Which robotaxis operate in Austin?"
        """
        return self._call("ask_deploy", {"question": question})

    def deploy_get_record(self, entity: str, type: Optional[str] = None) -> str:
        """Fetch one DEPLOY record by name, slug or id, with its current facts, sources and record URL.

        Args:
            entity (str): Name, slug or id, e.g. "Tesla Optimus" or "waymo".
            type (Optional[str]): Optional record type: company, model, deployment, location,
                incident, regulation, brain or person.
        """
        return self._call("get_record", {"entity": entity, "type": type})
