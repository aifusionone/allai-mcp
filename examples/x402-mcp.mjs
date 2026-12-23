// Pays allai-api per call in USDC on Base with x402.
// Needs EVM_PRIVATE_KEY (0x-prefixed hex) of a wallet holding a little USDC on Base.
// npm i @x402/fetch @x402/mcp @x402/evm viem @modelcontextprotocol/sdk
import { x402Client, wrapMCPClientWithPayment } from "@x402/mcp";
import { registerExactEvmScheme } from "@x402/evm/exact/client";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { privateKeyToAccount } from "viem/accounts";

const rawKey = process.env.EVM_PRIVATE_KEY?.trim();
if (!rawKey) {
  console.error("Set EVM_PRIVATE_KEY (0x-prefixed hex private key) before running.");
  process.exit(1);
}
const privateKey = rawKey.startsWith("0x") ? rawKey : `0x${rawKey}`;

const client = new x402Client();
registerExactEvmScheme(client, { signer: privateKeyToAccount(privateKey) });

const mcp = new Client({ name: "my-agent", version: "1.0.0" });
await mcp.connect(new StreamableHTTPClientTransport(new URL("https://allai-api.allaihq.workers.dev/mcp")));
try {
  const paid = wrapMCPClientWithPayment(mcp, client);
  const r = await paid.callTool("amount_to_words", { amount: "1234.56", currency: "USD" });
  console.log(r.paymentMade ? "paid" : "free trial", r.paymentResponse || "", JSON.stringify(r.structuredContent?.result));
} finally {
  await mcp.close();
}
