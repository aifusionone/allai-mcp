# Generate a barcode in n8n

An n8n workflow that makes a Code 128, EAN-13, EAN-8 or UPC-A barcode as SVG and/or PNG. For the retail symbologies the check digit is computed or verified. It calls the All AI Data API tool `barcode` and returns a file you can send on (binary data in n8n) plus a few summary fields.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/barcode/

## Import

1. In n8n choose **Workflows > Import from File** and pick `generate-barcode.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/generate-barcode.json`](../../sample-requests/generate-barcode.json).
3. Click **Test workflow**.

Options: `symbology`, `height`, `module_width`, `show_text`, `dark`, `light`, `format`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/barcode/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
