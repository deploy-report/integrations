import { test } from "node:test";
import assert from "node:assert/strict";
import { deployTools, callDeploy } from "../dist/index.js";

test("tool names and schemas", () => {
  const t = deployTools();
  assert.deepEqual(Object.keys(t), ["deploy_ask", "deploy_get_record"]);
  assert.equal(typeof t.deploy_ask.execute, "function");
});

test("routes to the right MCP tool and drops undefined args", async () => {
  const seen = [];
  const fakeFetch = async (_url, init) => {
    seen.push(JSON.parse(init.body).params);
    return new Response(JSON.stringify({ result: { content: [{ type: "text", text: "ok" }] } }), { status: 200 });
  };
  const t = deployTools({ fetch: fakeFetch });
  assert.equal(await t.deploy_get_record.execute({ entity: "waymo" }, { toolCallId: "1", messages: [] }), "ok");
  assert.deepEqual(seen, [{ name: "get_record", arguments: { entity: "waymo" } }]);
});

test("errors surface", async () => {
  const fakeFetch = async () => new Response(JSON.stringify({ result: { isError: true, content: [{ type: "text", text: "nope" }] } }), { status: 200 });
  await assert.rejects(callDeploy("ask_deploy", { question: "x" }, { fetch: fakeFetch }), /nope/);
});

test("live", { skip: process.env.DEPLOY_LIVE !== "1" }, async () => {
  const t = deployTools();
  const a = await t.deploy_ask.execute({ question: "Which robotaxis operate in Austin?" }, { toolCallId: "1", messages: [] });
  assert.match(a, /registry\.deploy\.report/);
  const r = await t.deploy_get_record.execute({ entity: "waymo", type: "company" }, { toolCallId: "2", messages: [] });
  assert.match(r, /Waymo/);
});
