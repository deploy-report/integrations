import pytest

from langchain_deploy import DeployAsk, DeployGetRecord

pytestmark = pytest.mark.integration


def test_live_ask():
    out = DeployAsk().invoke({"question": "Which robotaxis operate in Austin?"})
    assert "registry.deploy.report" in out


def test_live_get_record():
    out = DeployGetRecord().invoke({"entity": "waymo", "type": "company"})
    assert "Waymo" in out
