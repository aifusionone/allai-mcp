#!/usr/bin/env node
/**
 * Repository integrity validator for allai-mcp.
 * Zero external dependencies. Runs offline against all checked-in files.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

function walk(dir) {
  const out = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === ".git" || entry.name === "node_modules" || entry.name === "__pycache__") continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walk(full));
    else out.push(full);
  }
  return out;
}

export function validateRepo(rootDir = ROOT) {
  const errors = [];
  const stats = {
    totalFiles: 0,
    jsonFiles: 0,
    openapiFiles: 0,
    postmanFiles: 0,
    n8nFiles: 0,
    makeFiles: 0,
    sampleRequests: 0,
    markdownLinksChecked: 0,
  };

  const files = walk(rootDir);
  stats.totalFiles = files.length;
  const rel = (p) => path.relative(rootDir, p).split(path.sep).join("/");

  // 1. JSON parsing
  const parsedJson = new Map();
  for (const f of files) {
    if (!f.endsWith(".json")) continue;
    stats.jsonFiles += 1;
    try {
      parsedJson.set(rel(f), JSON.parse(fs.readFileSync(f, "utf8")));
    } catch (err) {
      errors.push(`Invalid JSON in ${rel(f)}: ${err.message}`);
    }
  }

  // 2. Registry & extension manifests
  const serverJson = parsedJson.get("server.json");
  const serverMachJson = parsedJson.get("server.machines.json");
  const geminiJson = parsedJson.get("gemini-extension.json");
  if (!serverJson?.name || !serverJson?.version || !Array.isArray(serverJson?.remotes) || serverJson.remotes.length === 0) {
    errors.push("server.json missing required name/version/remotes");
  }
  if (!serverMachJson?.name || !serverMachJson?.version || !Array.isArray(serverMachJson?.remotes) || serverMachJson.remotes.length === 0) {
    errors.push("server.machines.json missing required name/version/remotes");
  }
  if (!geminiJson?.name || !geminiJson?.version || !geminiJson?.mcpServers?.["allai-api"]?.httpUrl) {
    errors.push("gemini-extension.json missing required name/version/mcpServers.allai-api.httpUrl");
  } else if (serverJson?.version && geminiJson.version !== serverJson.version) {
    errors.push(`gemini-extension.json version (${geminiJson.version}) != server.json version (${serverJson.version})`);
  }

  // 3. OpenAPI specs
  for (const f of ["openapi/allai-api-lite.json", "openapi/allai-machines.json"]) {
    const spec = parsedJson.get(f);
    if (!spec) {
      errors.push(`Missing OpenAPI spec: ${f}`);
      continue;
    }
    stats.openapiFiles += 1;
    if (!String(spec.openapi || "").startsWith("3.")) {
      errors.push(`${f}: expected OpenAPI 3.x, got ${spec.openapi}`);
    }
    const pathCount = Object.keys(spec.paths || {}).length;
    if (pathCount === 0) errors.push(`${f}: has 0 paths`);
  }

  // 4. Postman collections
  for (const f of ["postman/allai-api.postman_collection.json", "postman/allai-machines.postman_collection.json"]) {
    const col = parsedJson.get(f);
    if (!col) {
      errors.push(`Missing Postman collection: ${f}`);
      continue;
    }
    stats.postmanFiles += 1;
    if (!col.info?.name || !col.info?.schema || !Array.isArray(col.item) || col.item.length === 0) {
      errors.push(`${f}: invalid Postman collection structure`);
    }
  }

  // 5. Integrations consistency (sample-requests, n8n, make)
  const sampleDir = path.join(rootDir, "integrations/sample-requests");
  const n8nDir = path.join(rootDir, "integrations/n8n");
  const makeDir = path.join(rootDir, "integrations/make");
  const sampleSlugs = fs.readdirSync(sampleDir).filter((f) => f.endsWith(".json")).map((f) => f.replace(/\.json$/, "")).sort();
  const n8nSlugs = fs.readdirSync(n8nDir).filter((f) => fs.statSync(path.join(n8nDir, f)).isDirectory()).sort();
  const makeSlugs = fs.readdirSync(makeDir).filter((f) => fs.statSync(path.join(makeDir, f)).isDirectory()).sort();
  stats.sampleRequests = sampleSlugs.length;

  if (JSON.stringify(sampleSlugs) !== JSON.stringify(n8nSlugs)) {
    errors.push(`n8n slugs mismatch sample-requests: ${n8nSlugs} vs ${sampleSlugs}`);
  }
  if (JSON.stringify(sampleSlugs) !== JSON.stringify(makeSlugs)) {
    errors.push(`make slugs mismatch sample-requests: ${makeSlugs} vs ${sampleSlugs}`);
  }

  for (const slug of n8nSlugs) {
    const wfPath = `integrations/n8n/${slug}/${slug}.n8n.json`;
    const wf = parsedJson.get(wfPath);
    if (!wf) {
      errors.push(`Missing n8n workflow: ${wfPath}`);
      continue;
    }
    stats.n8nFiles += 1;
    const urls = (wf.nodes || []).map((n) => n.parameters?.url).filter(Boolean);
    if (!urls.some((u) => u.startsWith("https://allai-api.allaihq.workers.dev/v1/tools/") && u.includes("ref=n8n"))) {
      errors.push(`${wfPath}: missing valid allai-api ?ref=n8n URL`);
    }
  }

  for (const slug of makeSlugs) {
    const bpPath = `integrations/make/${slug}/${slug}.make-blueprint.json`;
    const bp = parsedJson.get(bpPath);
    if (!bp) {
      errors.push(`Missing Make blueprint: ${bpPath}`);
      continue;
    }
    stats.makeFiles += 1;
    const urls = (bp.flow || []).map((n) => n.mapper?.url).filter(Boolean);
    if (!urls.some((u) => u.startsWith("https://allai-api.allaihq.workers.dev/v1/tools/") && u.includes("ref=make"))) {
      errors.push(`${bpPath}: missing valid allai-api ?ref=make URL`);
    }
  }

  // 6. Client examples
  for (const [k, v] of parsedJson.entries()) {
    if (!k.startsWith("examples/")) continue;
    const servers = v.mcpServers || v.servers;
    if (!servers || !servers["allai-api"]) {
      errors.push(`${k}: missing mcpServers/servers allai-api entry`);
    }
  }

  // 7. Local Markdown links
  const mdFiles = files.filter((f) => f.endsWith(".md"));
  for (const f of mdFiles) {
    const txt = fs.readFileSync(f, "utf8");
    const dir = path.dirname(f);
    for (const m of txt.matchAll(/\]\(([^)#\s]+)\)/g)) {
      const target = m[1];
      if (/^(https?:|mailto:)/i.test(target)) continue;
      stats.markdownLinksChecked += 1;
      const resolved = path.resolve(dir, target);
      if (!fs.existsSync(resolved)) {
        errors.push(`Broken local link in ${rel(f)}: ${target}`);
      }
    }
  }

  // 8. Secret & banned-phrase scan
  const secretRe = /(ak_live_(?!YOUR_KEY)[A-Za-z0-9]{12,}|sk_live_[A-Za-z0-9]{12,}|gho_[A-Za-z0-9]{12,}|ghp_[A-Za-z0-9]{12,}|xai-[A-Za-z0-9]{12,})/;
  const bannedRe = new RegExp(["pub" + "lic", "dom" + "ain"].join("[\\s_-]+"), "i");
  for (const f of files) {
    if (/\.(png|jpg|jpeg|gif|ico|webp)$/i.test(f)) continue;
    const rf = rel(f);
    if (rf === "scripts/validate-repo.mjs") continue;
    const txt = fs.readFileSync(f, "utf8");
    if (secretRe.test(txt)) errors.push(`Potential hardcoded secret in ${rf}`);
    if (bannedRe.test(txt)) errors.push(`Disallowed phrase hit in ${rf}`);
  }

  return { ok: errors.length === 0, errors, stats };
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const result = validateRepo();
  console.log("Validation stats:", JSON.stringify(result.stats));
  if (!result.ok) {
    for (const e of result.errors) console.error("ERROR:", e);
    process.exit(1);
  }
  console.log("ALL REPOSITORY CHECKS PASSED (0 errors)");
}
