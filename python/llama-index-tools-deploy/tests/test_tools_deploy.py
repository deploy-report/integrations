import pytest
from llama_index.core.tools.tool_spec.base import BaseToolSpec

from llama_index.tools.deploy import DeployToolSpec


def test_class():
    assert BaseToolSpec.__name__ in [b.__name__ for b in DeployToolSpec.__mro__]


def test_tool_list():
    names = [t.metadata.name for t in DeployToolSpec().to_tool_list()]
    assert names == ["deploy_ask", "deploy_get_record"]


def test_routes(monkeypatch):
    calls = []
    spec = DeployToolSpec()
    monkeypatch.setattr(spec, "_call", lambda tool, args: calls.append((tool, args)) or "ok")
    spec.deploy_ask("Which robotaxis operate in Austin?")
    spec.deploy_get_record("waymo", "company")
    assert calls == [("ask_deploy", {"question": "Which robotaxis operate in Austin?"}), ("get_record", {"entity": "waymo", "type": "company"})]


@pytest.mark.integration
def test_live():
    spec = DeployToolSpec()
    assert "registry.deploy.report" in spec.deploy_ask("Which robotaxis operate in Austin?")
    assert "Waymo" in spec.deploy_get_record("waymo", "company")
