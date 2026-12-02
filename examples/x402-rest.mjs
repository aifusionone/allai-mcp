// Pays allai-api per call in USDC on Base with x402. Needs EVM_PRIVATE_KEY of a wallet holding a little USDC on Base.
// npm i @x402/fetch @x402/mcp @x402/evm viem @modelcontextprotocol/sdk
import { wrapFetchWithPayment, x402Client } from "@x402/fetch";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { privateKeyToAccount } from "viem/accounts";
const client = new x402Client();
registerExactEvmScheme(client, { signer: privateKeyToAccount(process.env.EVM_PRIVATE_KEY) });
const pay = wrapFetchWithPayment(fetch, client);
const r = await pay("https://allai-api.allaihq.workers.dev/v1/tools/amount_to_words", {
  method: "POST", headers: { "content-type": "application/json" },
  body: JSON.stringify({ amount: "1234.56", currency: "USD" }),
});
console.log(r.status, await r.json());
