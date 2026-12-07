export const DEFAULT_ENDPOINT = "https://registry.deploy.report/mcp";

export type DeployOptions = { endpoint?: string; fetch?: typeof fetch; timeoutMs?: number };

let nextId = 1;

/** Calls one of DEPLOY's public MCP tools (JSON-RPC over HTTP, no key) and returns its text answer. */
export async function callDeploy(tool: string, args: Record<string, unknown>, opts: DeployOptions = {}): Promise<string> {
  const f = opts.fetch ?? fetch;
  const clean = Object.fromEntries(Object.entries(args).filter(([, v]) => v !== undefined && v !== null));
  const res = await f(opts.endpoint ?? DEFAULT_ENDPOINT, {
    method: "POST",
    headers: { "content-type": "application/json", accept: "application/json, text/event-stream", "user-agent": "deploy-report-ai-sdk/0.1.0" },
    body: JSON.stringify({ jsonrpc: "2.0", id: nextId++, method: "tools/call", params: { name: tool, arguments: clean } }),
    signal: AbortSignal.timeout(opts.timeoutMs ?? 30_000),
  });
  if (!res.ok) throw new Error(`DEPLOY returned HTTP ${res.status}`);
  const body = (await res.json()) as { error?: { message?: string }; result?: { isError?: boolean; content?: Array<{ type: string; text?: string }> } };
  if (body.error) throw new Error(body.error.message ?? "DEPLOY returned an error");
  const text = (body.result?.content ?? []).filter((c) => c.type === "text").map((c) => c.text ?? "").join("\n").trim();
  if (body.result?.isError) throw new Error(text || "DEPLOY returned an error");
  return text;
}
