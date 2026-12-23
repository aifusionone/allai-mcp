import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

import { validateRepo } from "../scripts/validate-repo.mjs";
import { fetchToolCount } from "../tool-count.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

test("validateRepo passes with zero errors", () => {
  const res = validateRepo(ROOT);
  assert.equal(res.ok, true, `Unexpected errors: ${res.errors.join("; ")}`);
  assert.ok(res.stats.jsonFiles >= 46);
  assert.equal(res.stats.sampleRequests, 10);
  assert.equal(res.stats.n8nFiles, 10);
  assert.equal(res.stats.makeFiles, 10);
});

test("TOOLS.md has current generated table with >= 1300 tools", () => {
  const content = fs.readFileSync(path.join(ROOT, "TOOLS.md"), "utf8");
  const rows = content.match(/^\| `[a-z0-9_]+` \|/gm) || [];
  assert.ok(rows.length >= 1300, `Expected >= 1300 tools in TOOLS.md, got ${rows.length}`);
});

test("openapi/allai-machines.json covers all 6 plugins and >= 170 tools", () => {
  const spec = JSON.parse(fs.readFileSync(path.join(ROOT, "openapi/allai-machines.json"), "utf8"));
  const paths = Object.keys(spec.paths || {});
  assert.ok(paths.length >= 170, `Expected >= 170 paths, got ${paths.length}`);
  const tags = new Set(paths.flatMap((p) => spec.paths[p].post?.tags || []));
  for (const expected of ["water", "energy", "drones", "mobility", "robots", "universal"]) {
    assert.ok(tags.has(expected), `Missing tag ${expected} in openapi/allai-machines.json`);
  }
});

test("README.md has no corrupted '0 more' pricing rows", () => {
  const readme = fs.readFileSync(path.join(ROOT, "README.md"), "utf8");
  assert.equal(/^\|\s*0 more\b/m.test(readme), false, "Found corrupted '0 more' row in README.md");
});

test("fetchToolCount rounds down to nearest 100 by default and supports --exact", async () => {
  const mockFetch = async () => ({
    ok: true,
    status: 200,
    json: async () => ({ count: 1389 }),
  });
  assert.equal(await fetchToolCount({ fetchImpl: mockFetch }), "over 1,300");
  assert.equal(await fetchToolCount({ fetchImpl: mockFetch, exact: true }), "1,389");
});

test("fetchToolCount throws on HTTP error or invalid payload", async () => {
  await assert.rejects(
    () => fetchToolCount({ fetchImpl: async () => ({ ok: false, status: 503 }) }),
    /HTTP 503/
  );
  await assert.rejects(
    () => fetchToolCount({ fetchImpl: async () => ({ ok: true, status: 200, json: async () => ({}) }) }),
    /missing numeric count/
  );
});
