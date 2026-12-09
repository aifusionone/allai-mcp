# Generate a QR code in Make

A Make scenario blueprint that makes a standard QR code (ISO/IEC 18004) from text or a URL, or from a Wi-Fi, email, phone, SMS, vCard or geo preset, as SVG and PNG. It calls the All AI Data API tool `qr_code` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/qr-code/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `generate-qr-code.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/generate-qr-code.json`](../../sample-requests/generate-qr-code.json).
3. Run once. Module 2 sets the variables: `file_name`, `file`, `version`, `modules`, `billing_mode`, `credits_remaining`.

Set `type` to `wifi`, `vcard` and so on and pass `data`. Set `ecc` (L, M, Q, H) and `format` (`svg`, `png`, `both`).

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/qr-code/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
