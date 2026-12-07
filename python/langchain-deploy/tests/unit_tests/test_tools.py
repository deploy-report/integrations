import pytest

from langchain_deploy import DeployAsk, DeployClient, DeployError, DeployGetRecord, DeployToolkit


class FakeClient(DeployClient):
    def __init__(self):
        super().__init__()
        self.calls = []

    def call(self, tool, arguments):
        self.calls.append((tool, arguments))
        return f"{tool}:{arguments}"


def test_toolkit_names():
    names = [t.name for t in DeployToolkit().get_tools()]
    assert names == ["deploy_ask", "deploy_get_record"]


def test_ask_routes_to_ask_deploy():
    c = FakeClient()
    out = DeployAsk(client=c).invoke({"question": "Which robotaxis operate in Austin?"})
    assert c.calls == [("ask_deploy", {"question": "Which robotaxis operate in Austin?"})]
    assert out.startswith("ask_deploy")


def test_get_record_passes_type():
    c = FakeClient()
    DeployGetRecord(client=c).invoke({"entity": "waymo", "type": "company"})
    assert c.calls == [("get_record", {"entity": "waymo", "type": "company"})]


def test_payload_drops_none():
    p = DeployClient()._payload("get_record", {"entity": "waymo", "type": None})
    assert p["params"] == {"name": "get_record", "arguments": {"entity": "waymo"}}


def test_text_and_errors():
    ok = {"result": {"content": [{"type": "text", "text": "hello"}]}}
    assert DeployClient._text(ok) == "hello"
    with pytest.raises(DeployError):
        DeployClient._text({"error": {"message": "bad"}})
    with pytest.raises(DeployError):
        DeployClient._text({"result": {"isError": True, "content": [{"type": "text", "text": "nope"}]}})
