# Generate a QR code in n8n

An n8n workflow that makes a standard QR code (ISO/IEC 18004) from text or a URL, or from a Wi-Fi, email, phone, SMS, vCard or geo preset, as SVG and PNG. It calls the All AI Data API tool `qr_code` and returns a file you can send on (binary data in n8n) plus a few summary fields.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/qr-code/

## Import

1. In n8n choose **Workflows > Import from File** and pick `generate-qr-code.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/generate-qr-code.json`](../../sample-requests/generate-qr-code.json).
3. Click **Test workflow**.

Set `type` to `wifi`, `vcard` and so on and pass `data`. Set `ecc` (L, M, Q, H) and `format` (`svg`, `png`, `both`).

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/qr-code/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
