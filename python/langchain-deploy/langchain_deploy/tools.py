"""LangChain tools for DEPLOY, the public registry of Physical AI."""

from __future__ import annotations

from typing import List, Literal, Optional, Type

from langchain_core.tools import BaseTool, BaseToolkit
from pydantic import BaseModel, ConfigDict, Field

from ._client import DeployClient

RecordType = Literal["company", "model", "deployment", "location", "incident", "regulation", "brain", "person"]


class DeployAskInput(BaseModel):
    question: str = Field(description="A plain-language question, e.g. 'Which robotaxis operate in Austin?'")


class DeployGetRecordInput(BaseModel):
    entity: str = Field(description="Name, slug or id of the record, e.g. 'Tesla Optimus' or 'waymo'.")
    type: Optional[RecordType] = Field(default=None, description="Optional record type to restrict the lookup.")


class DeployAsk(BaseTool):
    """Answer a question about robots, robotaxis, humanoids, drones and the companies behind them."""

    name: str = "deploy_ask"
    description: str = (
        "Answer a plain-language question from DEPLOY, the public registry of Physical AI: robots, robotaxis, "
        "humanoids, drones, and the companies, chips and data centers behind them. Covers makers, models, "
        "deployments by city, incidents, regulations, prices and funding. The answer cites record URLs and "
        "sources, and says when the registry does not hold something."
    )
    args_schema: Type[BaseModel] = DeployAskInput
    client: DeployClient = Field(default_factory=DeployClient, exclude=True)
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _run(self, question: str, run_manager=None) -> str:  # type: ignore[override]
        return self.client.call("ask_deploy", {"question": question})

    async def _arun(self, question: str, run_manager=None) -> str:  # type: ignore[override]
        return await self.client.acall("ask_deploy", {"question": question})


class DeployGetRecord(BaseTool):
    """Fetch one DEPLOY record (company, robot model, deployment, place, incident, rule)."""

    name: str = "deploy_get_record"
    description: str = (
        "Fetch one record from DEPLOY, the public registry of Physical AI, by name, slug or id: a company, robot "
        "model, deployment, location, incident, regulation, AI system or person. Returns the record's current "
        "facts with their sources and the record URL."
    )
    args_schema: Type[BaseModel] = DeployGetRecordInput
    client: DeployClient = Field(default_factory=DeployClient, exclude=True)
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _run(self, entity: str, type: Optional[str] = None, run_manager=None) -> str:  # type: ignore[override]
        return self.client.call("get_record", {"entity": entity, "type": type})

    async def _arun(self, entity: str, type: Optional[str] = None, run_manager=None) -> str:  # type: ignore[override]
        return await self.client.acall("get_record", {"entity": entity, "type": type})


class DeployToolkit(BaseToolkit):
    """Both DEPLOY tools, sharing one client."""

    client: DeployClient = Field(default_factory=DeployClient)
    model_config = ConfigDict(arbitrary_types_allowed=True)

    def get_tools(self) -> List[BaseTool]:
        return [DeployAsk(client=self.client), DeployGetRecord(client=self.client)]
