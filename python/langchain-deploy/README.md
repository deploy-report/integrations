# langchain-deploy

LangChain tools for [DEPLOY](https://registry.deploy.report), the public registry of Physical AI: robots, robotaxis, humanoids, drones, and the companies, chips and data centers behind them.

Every answer cites the record URL and the source behind each fact, says how well it is verified, and says plainly when the registry does not hold something. Read access is free and needs no key.

## Install

```bash
pip install langchain-deploy
```

## Tools

| Tool | What it does |
|---|---|
| `deploy_ask` | Answers a plain-language question: makers, models, deployments by city, incidents, regulations, prices, funding. |
| `deploy_get_record` | Fetches one record by name, slug or id (company, robot model, deployment, location, incident, regulation, AI system, person). |

## Example

```python
from langchain_deploy import DeployAsk, DeployGetRecord, DeployToolkit

print(DeployAsk().invoke({"question": "Which robotaxis operate in Austin?"}))
print(DeployGetRecord().invoke({"entity": "Unitree G1", "type": "model"}))

# Give both tools to an agent
tools = DeployToolkit().get_tools()
```

The tools call DEPLOY's public MCP server at `https://registry.deploy.report/mcp`. Pass `DeployClient(endpoint=...)` to point them elsewhere.

## Tests

```bash
pip install -e '.[test]'
pytest -m "not integration"   # offline
pytest -m integration          # calls the live server
```

## License

MIT
