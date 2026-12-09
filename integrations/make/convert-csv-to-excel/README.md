# Convert CSV to Excel (.xlsx) in Make

A Make scenario blueprint that converts CSV text, row arrays or JSON records into a real .xlsx workbook with a bold frozen header and sized columns. ZIP codes and IDs with leading zeros stay text, and nothing is written as a formula. It calls the All AI Data API tool `csv_to_xlsx` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/csv-to-xlsx/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `convert-csv-to-excel.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-csv-to-excel.json`](../../sample-requests/convert-csv-to-excel.json).
3. Run once. Module 2 sets the variables: `file_name`, `file`, `cells`, `billing_mode`, `credits_remaining`.

Send `csv` (text) instead of `records`, or `sheets` for several sheets. The delimiter is detected.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/csv-to-xlsx/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
