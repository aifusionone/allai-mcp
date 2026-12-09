# Create an invoice PDF in n8n

An n8n workflow that turns line items into a finished invoice (or quote) PDF with the All AI Data API tool `invoice_quote_pdf`. All the math (quantities, tax, discounts, shipping, amount paid) is done server-side in integer cents, and the PDF comes back as n8n binary data you can email, upload to Drive or attach to a CRM record.

- **Price:** 20 credits ($0.02) per document. Failed calls are free. No subscription.
- **Free trial:** leave `api_key` empty and it uses the keyless trial (3 calls per network per day).
- **Try it in a browser first:** https://allaiforms.com/api-tools/invoice-quote-pdf/

## Import

1. In n8n, open **Workflows > Import from File** and pick `create-invoice-pdf.n8n.json`.
2. Open the **Invoice data** node and edit `invoice` (seller, buyer, items, tax_rate...). The schema is in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json).
3. Click **Test workflow**. The **Files to binary** node outputs `invoice-<number>.pdf` plus `total`, `balance_due` and your credit balance.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits, about 60 invoices) at https://allaiforms.com/api-tools/invoice-quote-pdf/. The key is shown on the page right after checkout. Paste it into `api_key`, or better, delete the Authorization header line and use an n8n **Header Auth** credential named `Authorization` with value `Bearer ak_live_...`.

## Nodes

| Node | What it does |
| --- | --- |
| Invoice data | Holds `api_key` and the `invoice` JSON |
| All AI: invoice_quote_pdf | `POST https://allai-api.allaihq.workers.dev/v1/tools/invoice_quote_pdf` |
| Files to binary | Decodes the base64 PDF into n8n binary data |

Set `expected_total` to have the call fail (free) if the computed total does not match yours. Set `format` to `docx` or `both` to also get a Word file.

## Tested

Run headless with n8n 1.123 (`n8n execute`) against the live API on 2026-12-08: HTTP 200, a 16.9 kB PDF, total 1493.85, 20 credits charged. The keyless path was checked against a local mock to confirm n8n sends an empty Authorization header, which the API treats as the free trial.

Operated by All AI LLC. Documents are drafts built from the data you supply, not tax or legal advice. Contact ops@allaiforms.com.
