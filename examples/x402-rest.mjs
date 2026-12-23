// Pays allai-api per call in USDC on Base with x402.
// Needs EVM_PRIVATE_KEY (0x-prefixed hex) of a wallet holding a little USDC on Base.
// npm i @x402/fetch @x402/evm viem
import { wrapFetchWithPayment, x402Client } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { privateKeyToAccount } from "viem/accounts";

const rawKey = process.env.EVM_PRIVATE_KEY?.trim();
if (!rawKey) {
  console.error("Set EVM_PRIVATE_KEY (0x-prefixed hex private key) before running.");
  process.exit(1);
}
const privateKey = rawKey.startsWith("0x") ? rawKey : `0x${rawKey}`;

const client = new x402Client();
registerExactEvmScheme(client, { signer: privateKeyToAccount(privateKey) });
const pay = wrapFetchWithPayment(fetch, client);

const r = await pay("https://allai-api.allaihq.workers.dev/v1/tools/amount_to_words", {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify({ amount: "1234.56", currency: "USD" }),
  signal: AbortSignal.timeout(30_000),
});
const text = await r.text();
let body;
try {
  body = JSON.parse(text);
} catch {
  body = text;
}
console.log(r.status, body);
if (!r.ok) process.exit(1);
