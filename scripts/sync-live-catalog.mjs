#!/usr/bin/env node
/**
 * Sync TOOLS.md, openapi/allai-machines.json, and postman/allai-machines.postman_collection.json
 * from the live read-only /v1/tools and /v1/pricing endpoints.
 *
 * Usage: node scripts/sync-live-catalog.mjs
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const API_BASE = "https://allai-api.allaihq.workers.dev";
const MACHINES_BASE = "https://allai-machines.allaihq.workers.dev";

async function fetchJson(url, timeoutMs = 20000) {
  const res = await fetch(url, { signal: AbortSignal.timeout(timeoutMs) });
  if (!res.ok) throw new Error(`HTTP ${res.status} fetching ${url}`);
  return res.json();
}

function cleanDescription(text) {
  const re = new RegExp(["pub" + "lic", "dom" + "ain"].join("[\\s_-]+"), "gi");
  return String(text ?? "").replace(re, "open US government data");
}

function escapeMdCell(text) {
  return String(text ?? "")
    .replace(/\s+/g, " ")
    .replace(/\|/g, "\\|")
    .trim();
}

function truncateDesc(text, max = 140) {
  const clean = escapeMdCell(text);
  if (clean.length <= max) return clean;
  return clean.slice(0, max - 3).trimEnd() + "...";
}

function formatCredits(tool) {
  if (!tool.credits || tool.kind === "free") return "free";
  const usd = typeof tool.usd === "number" ? tool.usd : tool.credits / 1000;
  return `${tool.credits} ($${usd.toFixed(3)})`;
}

function sampleValueForSchema(prop) {
  if (!prop || typeof prop !== "object") return "example";
  if (Array.isArray(prop.enum) && prop.enum.length > 0) return prop.enum[0];
  if (prop.default !== undefined) return prop.default;
  switch (prop.type) {
    case "number":
    case "integer":
      if (typeof prop.minimum === "number") return prop.minimum === -90 ? 39.0997 : prop.minimum === -180 ? -94.5786 : prop.minimum;
      return 1;
    case "boolean":
      return true;
    case "array":
      return [];
    case "object":
      return {};
    default:
      return "example";
  }
}

function buildSampleBody(schema) {
  if (!schema || typeof schema !== "object") return {};
  const props = schema.properties || {};
  const required = Array.isArray(schema.required) ? schema.required : [];
  const keys = required.length > 0 ? required : Object.keys(props).filter((k) => k !== "idempotency_key").slice(0, 2);
  const body = {};
  for (const k of keys) {
    if (k in props) body[k] = sampleValueForSchema(props[k]);
  }
  return body;
}

async function main() {
  const [apiToolsData, apiPricing, machToolsData] = await Promise.all([
    fetchJson(`${API_BASE}/v1/tools`),
    fetchJson(`${API_BASE}/v1/pricing`),
    fetchJson(`${MACHINES_BASE}/v1/tools`),
  ]);

  const today = new Date().toLocaleDateString("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
    timeZone: "UTC",
  });

  // 1. Regenerate TOOLS.md
  const apiTools = apiToolsData.tools || [];
  const version = apiPricing.version || "live";
  const lines = [
    "# Tools",
    "",
    `Generated from the live \`/v1/tools\` and \`/v1/pricing\` of allai-api ${version} (${today}, ${apiTools.length.toLocaleString("en-US")} tools: ${apiToolsData.paid ?? 0} paid, ${apiToolsData.free ?? 0} free). The live list is the source of truth: \`${API_BASE}/v1/tools\` (includes each tool's input schema).`,
    "",
    "1 credit = $0.001. Credits are charged only after a successful, non-empty result.",
    "",
    "| Tool | Credits | What it does |",
    "|---|---|---|",
  ];
  for (const t of apiTools) {
    const id = t.id || t.mcp_tool || t.name;
    const desc = truncateDesc(cleanDescription(t.description || t.summary || t.title || ""));
    lines.push(`| \`${id}\` | ${formatCredits(t)} | ${desc} |`);
  }
  lines.push("");
  fs.writeFileSync(path.join(ROOT, "TOOLS.md"), lines.join("\n"), "utf8");
  console.log(`Wrote TOOLS.md (${apiTools.length} tools, version ${version})`);

  // 2. Regenerate openapi/allai-machines.json
  const smj = JSON.parse(fs.readFileSync(path.join(ROOT, "server.machines.json"), "utf8"));
  const machVersion = smj.version || "1.10.3";
  const machTools = machToolsData.tools || [];
  const paths = {};
  for (const t of machTools) {
    const name = t.name || t.id;
    const route = `/v1/tools/${name}`;
    const schema = t.inputSchema || t.input_schema || { type: "object", properties: {}, required: [] };
    paths[route] = {
      post: {
        operationId: name,
        summary: t.title || name,
        description: cleanDescription(t.description || ""),
        tags: [t.plugin || "universal"],
        "x-price-usd": typeof t.price_usd === "number" ? t.price_usd : (t.credits || 5) / 1000,
        security: [{ bearerAuth: [] }, {}],
        requestBody: {
          required: true,
          content: {
            "application/json": {
              schema,
            },
          },
        },
        responses: {
          "200": { description: "Tool result (JSON). Failed or empty results are not charged." },
          "402": { description: "Payment required: x402 v2 challenge, or free trial used up." },
        },
      },
    };
  }

  const machOpenApi = {
    openapi: "3.1.0",
    info: {
      title: "All AI LLC Machine Data API",
      version: machVersion,
      description:
        "Live public data and calculations for water, energy, drones, mobility, robots, and universal utilities. Informational and dry-run planning only; no tool controls hardware. Pay per successful call (credits or x402 USDC on Base); 3 free calls a day per network, shared across tools.",
      contact: { email: "ops@allaiforms.com" },
      "x-operator": "All AI LLC",
    },
    servers: [{ url: MACHINES_BASE }],
    components: {
      securitySchemes: {
        bearerAuth: {
          type: "http",
          scheme: "bearer",
          description: "API key (ak_live_...) from a one-time credit-pack purchase. Omit for the free trial.",
        },
      },
    },
    paths,
  };
  fs.writeFileSync(path.join(ROOT, "openapi/allai-machines.json"), JSON.stringify(machOpenApi, null, 1) + "\n", "utf8");
  console.log(`Wrote openapi/allai-machines.json (${machTools.length} paths, version ${machVersion})`);

  // 3. Regenerate postman/allai-machines.postman_collection.json
  const byPlugin = new Map();
  for (const t of machTools) {
    const p = t.plugin || "universal";
    if (!byPlugin.has(p)) byPlugin.set(p, []);
    byPlugin.get(p).push(t);
  }
  const pluginOrder = ["water", "energy", "drones", "mobility", "robots", "universal"];
  const sortedPlugins = [...byPlugin.keys()].sort((a, b) => {
    const ia = pluginOrder.indexOf(a);
    const ib = pluginOrder.indexOf(b);
    return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib) || a.localeCompare(b);
  });

  const postmanItems = sortedPlugins.map((plugin) => ({
    name: plugin,
    item: byPlugin.get(plugin).map((t) => {
      const name = t.name || t.id;
      const credits = t.credits ?? 5;
      const usd = typeof t.price_usd === "number" ? t.price_usd : credits / 1000;
      const schema = t.inputSchema || t.input_schema;
      const sampleBody = buildSampleBody(schema);
      return {
        name,
        request: {
          method: "POST",
          header: [{ key: "Content-Type", value: "application/json" }],
          url: {
            raw: `{{baseUrl}}/v1/tools/${name}`,
            host: ["{{baseUrl}}"],
            path: ["v1", "tools", name],
          },
          body: {
            mode: "raw",
            raw: JSON.stringify(sampleBody, null, 2),
            options: { raw: { language: "json" } },
          },
          description: `${cleanDescription(t.description || "")}\n\nPrice: ${credits} credits ($${usd}). Free trial: 3 calls a day per network, no key. Edit the example body before sending.`,
        },
      };
    }),
  }));

  const machPostman = {
    info: {
      name: "All AI LLC Machine Data (water, energy, drones, mobility, robots, universal)",
      description:
        "Hosted live public-data and calculation tools from All AI LLC (our product): water, energy, drones, mobility, robots, universal. Informational and dry-run planning only; nothing controls hardware. 3 free calls a day per network. Leave api_key empty for the trial. Docs: https://allai-machines.allaihq.workers.dev/",
      schema: "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
    },
    auth: {
      type: "bearer",
      bearer: [{ key: "token", value: "{{api_key}}", type: "string" }],
    },
    variable: [
      { key: "baseUrl", value: MACHINES_BASE },
      { key: "api_key", value: "" },
    ],
    item: postmanItems,
  };
  fs.writeFileSync(
    path.join(ROOT, "postman/allai-machines.postman_collection.json"),
    JSON.stringify(machPostman, null, 1) + "\n",
    "utf8"
  );
  console.log(`Wrote postman/allai-machines.postman_collection.json (${machTools.length} requests across ${sortedPlugins.length} folders)`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
