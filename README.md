# DEPLOY integrations

Framework integrations for [DEPLOY](https://registry.deploy.report), the public registry of Physical AI: robots, robotaxis, humanoids, drones, and the companies, chips and data centers behind them. Every answer cites the record URL and the source behind each fact, says how well it is verified, and says plainly when the registry does not hold something. Read access is free and needs no key.

| Package | Framework | Install |
|---|---|---|
| [`langchain-deploy`](python/langchain-deploy) | LangChain | `pip install langchain-deploy` |
| [`llama-index-tools-deploy`](python/llama-index-tools-deploy) | LlamaIndex | `pip install llama-index-tools-deploy` |
| [`deploy-report-ai-sdk`](js/deploy-report-ai-sdk) | Vercel AI SDK | `npm install deploy-report-ai-sdk` |

Each package wraps two tools from DEPLOY's public MCP server (`https://registry.deploy.report/mcp`): ask a plain-language question, and fetch one record. Any MCP client can also connect to that server directly. The REST API is described at `https://registry.deploy.report/v1/openapi.json`.

Releases publish from GitHub Actions with trusted publishing (no stored tokens): see `.github/workflows/`.

## License

MIT
