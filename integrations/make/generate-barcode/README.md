# Generate a barcode in Make

A Make scenario blueprint that makes a Code 128, EAN-13, EAN-8 or UPC-A barcode as SVG and/or PNG. For the retail symbologies the check digit is computed or verified. It calls the All AI Data API tool `barcode` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/barcode/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `generate-barcode.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/generate-barcode.json`](../../sample-requests/generate-barcode.json).
3. Run once. Module 2 sets the variables: `file_name`, `file`, `symbology`, `modules`, `billing_mode`, `credits_remaining`.

Options: `symbology`, `height`, `module_width`, `show_text`, `dark`, `light`, `format`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/barcode/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
