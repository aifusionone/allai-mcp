// Optional build step: print the live tool count from /v1/tools (read-only GET),
// rounded down to the nearest 100 as "over N".
// Usage:
//   node tool-count.mjs              -> e.g. "over 1,300"
//   node tool-count.mjs --exact      -> e.g. "1,389"
//   node tool-count.mjs --machines   -> live allai-machines count
import { fileURLToPath } from "node:url";

export const API_TOOLS_URL = "https://allai-api.allaihq.workers.dev/v1/tools";
export const MACHINES_TOOLS_URL = "https://allai-machines.allaihq.workers.dev/v1/tools";

export async function fetchToolCount({
  url = API_TOOLS_URL,
  exact = false,
  timeoutMs = 15_000,
  fetchImpl = fetch,
} = {}) {
  const res = await fetchImpl(url, { signal: AbortSignal.timeout(timeoutMs) });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} fetching ${url}`);
  }
  const data = await res.json();
  const count = Number(data?.count);
  if (!Number.isFinite(count) || count < 0) {
    throw new Error(`Unexpected /v1/tools payload from ${url}: missing numeric count`);
  }
  if (exact) {
    return count.toLocaleString("en-US");
  }
  return "over " + (Math.floor(count / 100) * 100).toLocaleString("en-US");
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const args = new Set(process.argv.slice(2));
  const url = args.has("--machines") ? MACHINES_TOOLS_URL : API_TOOLS_URL;
  const exact = args.has("--exact");
  fetchToolCount({ url, exact })
    .then((out) => console.log(out))
    .catch((err) => {
      console.error(err instanceof Error ? err.message : String(err));
      process.exit(1);
    });
}
