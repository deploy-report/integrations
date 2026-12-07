# llama-index-tools-deploy

A LlamaIndex tool spec for [DEPLOY](https://registry.deploy.report), the public registry of Physical AI: robots, robotaxis, humanoids, drones, and the companies, chips and data centers behind them.

Every answer cites the record URL and the source behind each fact, says how well it is verified, and says plainly when the registry does not hold something. Read access is free and needs no key.

## Install

```bash
pip install llama-index-tools-deploy
```

## Tools

- `deploy_ask(question)`: answers a plain-language question (makers, models, deployments by city, incidents, regulations, prices, funding).
- `deploy_get_record(entity, type=None)`: fetches one record by name, slug or id.

## Example

```python
from llama_index.tools.deploy import DeployToolSpec

spec = DeployToolSpec()
print(spec.deploy_ask("Which robotaxis operate in Austin?"))

# Give the tools to an agent
tools = spec.to_tool_list()
```

The tools call DEPLOY's public MCP server at `https://registry.deploy.report/mcp`.

## Tests

```bash
pip install -e '.[test]'
pytest -m "not integration"   # offline
pytest -m integration          # calls the live server
```

## License

MIT
