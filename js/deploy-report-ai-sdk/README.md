# deploy-report-ai-sdk

[Vercel AI SDK](https://ai-sdk.dev) tools for [DEPLOY](https://registry.deploy.report), the public registry of Physical AI: robots, robotaxis, humanoids, drones, and the companies, chips and data centers behind them.

Every answer cites the record URL and the source behind each fact, says how well it is verified, and says plainly when the registry does not hold something. Read access is free and needs no key.

## Install

```bash
npm install deploy-report-ai-sdk ai zod
```

## Tools

| Tool | What it does |
|---|---|
| `deploy_ask` | Answers a plain-language question: makers, models, deployments by city, incidents, regulations, prices, funding. |
| `deploy_get_record` | Fetches one record by name, slug or id (company, robot model, deployment, location, incident, regulation, AI system, person). |

## Example

```ts
import { generateText, stepCountIs } from "ai";
import { deployTools } from "deploy-report-ai-sdk";

const { text } = await generateText({
  model: "anthropic/claude-sonnet-5-5",
  tools: deployTools(),
  stopWhen: stepCountIs(5),
  prompt: "Which robotaxis operate in Austin, and who makes them?",
});
console.log(text);
```

The tools call DEPLOY's public MCP server at `https://registry.deploy.report/mcp`. Pass `{ endpoint }` to `deployTools()` to point them elsewhere.

## License

MIT
