# Create an invoice PDF in n8n

An n8n workflow that turns line items into a finished invoice or quote PDF. Tax, discounts, shipping and amount paid are calculated server-side in integer cents. It calls the All AI Data API tool `invoice_quote_pdf` and returns a file you can send on (binary data in n8n) plus a few summary fields.

- **Price:** 20 credits ($0.02) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/invoice-quote-pdf/

## Import

1. In n8n choose **Workflows > Import from File** and pick `create-invoice-pdf.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/create-invoice-pdf.json`](../../sample-requests/create-invoice-pdf.json).
3. Click **Test workflow**.

Set `expected_total` to make the call fail (free) when your total does not match the computed one. Set `format` to `docx` or `both` for a Word file too.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/invoice-quote-pdf/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
