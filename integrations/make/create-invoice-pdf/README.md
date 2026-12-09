# Create an invoice PDF in Make

A Make scenario blueprint that turns line items into a finished invoice or quote PDF. Tax, discounts, shipping and amount paid are calculated server-side in integer cents. It calls the All AI Data API tool `invoice_quote_pdf` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 20 credits ($0.02) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/invoice-quote-pdf/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `create-invoice-pdf.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/create-invoice-pdf.json`](../../sample-requests/create-invoice-pdf.json).
3. Run once. Module 2 sets the variables: `file_name`, `file`, `total`, `balance_due`, `billing_mode`, `credits_remaining`.

Set `expected_total` to make the call fail (free) when your total does not match the computed one. Set `format` to `docx` or `both` for a Word file too.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/invoice-quote-pdf/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
