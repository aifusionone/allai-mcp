// Optional build step: print the live tool count from /v1/tools (read-only GET), rounded down to the nearest 100 as "over N".
// usage: node tool-count.mjs   -> e.g. "over 1,100"
const r = await fetch("https://allai-api.allaihq.workers.dev/v1/tools"); const { count } = await r.json();
console.log("over " + (Math.floor(count / 100) * 100).toLocaleString("en-US"));
