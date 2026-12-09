# Create an invoice PDF in Make

A Make (formerly Integromat) scenario blueprint that turns line items into an invoice or quote PDF with the All AI Data API tool `invoice_quote_pdf`. The API does the math in integer cents and returns the PDF as base64, which the scenario turns into a binary file you can send to Gmail, Google Drive, Dropbox or any other module.

- **Price:** 20 credits ($0.02) per document. Failed calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header empty and it uses the keyless trial (3 calls per network per day).
- **Try it in a browser first:** https://allaiforms.com/api-tools/invoice-quote-pdf/

## Import

1. Create a new scenario, open the **...** menu and choose **Import Blueprint**.
2. Pick `create-invoice-pdf.make-blueprint.json`.
3. Open module 1 (**HTTP > Make a request**) and edit the JSON body (seller, buyer, items, tax_rate...). Map fields from earlier modules if you like.
4. Run once. Module 2 sets `pdf_name`, `pdf_file` (binary), `total`, `balance_due`, `billing_mode` and `credits_remaining`. Add e.g. **Google Drive > Upload a file** with File name `pdf_name` and Data `pdf_file`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits, about 60 invoices) at https://allaiforms.com/api-tools/invoice-quote-pdf/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

Full schema: [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json).

## Tested

On 2026-12-08 the module 1 request was replayed exactly as written in the blueprint (URL, method, headers, raw JSON body) against the live API: HTTP 200, PDF returned, total 1493.85, 20 credits charged, and every module 2 mapping path resolved. The blueprint was not imported into a Make account (we do not have one), so check the module versions after import.

Operated by All AI LLC. Documents are drafts built from the data you supply, not tax or legal advice. Contact ops@allaiforms.com.
