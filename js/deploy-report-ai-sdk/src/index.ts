import { tool } from "ai";
import { z } from "zod";
import { callDeploy, type DeployOptions } from "./client.js";

export { callDeploy, DEFAULT_ENDPOINT, type DeployOptions } from "./client.js";

const RECORD_TYPES = ["company", "model", "deployment", "location", "incident", "regulation", "brain", "person"] as const;

/** Answers a plain-language question from DEPLOY, the public registry of Physical AI. */
export function deployAsk(opts: DeployOptions = {}) {
  return tool({
    description:
      "Answer a plain-language question from DEPLOY, the public registry of Physical AI: robots, robotaxis, humanoids, drones, and the companies, chips and data centers behind them. Covers makers, models, deployments by city, incidents, regulations, prices and funding. The answer cites record URLs and sources, and says when the registry does not hold something.",
    inputSchema: z.object({ question: z.string().describe("A plain-language question, e.g. 'Which robotaxis operate in Austin?'") }),
    execute: async ({ question }) => callDeploy("ask_deploy", { question }, opts),
  });
}

/** Fetches one DEPLOY record by name, slug or id. */
export function deployGetRecord(opts: DeployOptions = {}) {
  return tool({
    description:
      "Fetch one record from DEPLOY, the public registry of Physical AI, by name, slug or id: a company, robot model, deployment, location, incident, regulation, AI system or person. Returns the record's current facts with their sources and the record URL.",
    inputSchema: z.object({
      entity: z.string().describe("Name, slug or id, e.g. 'Tesla Optimus' or 'waymo'."),
      type: z.enum(RECORD_TYPES).optional().describe("Optional record type to restrict the lookup."),
    }),
    execute: async ({ entity, type }) => callDeploy("get_record", { entity, type }, opts),
  });
}

/** Both DEPLOY tools, keyed by name, ready to pass as `tools` to generateText or streamText. */
export function deployTools(opts: DeployOptions = {}) {
  return { deploy_ask: deployAsk(opts), deploy_get_record: deployGetRecord(opts) };
}
