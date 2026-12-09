# Convert Markdown to PDF in n8n

An n8n workflow that converts Markdown, simple HTML or plain text (up to 200 KB) into a paginated PDF and/or Word file. Headings, lists, tables and code blocks are kept. It calls the All AI Data API tool `markdown_to_pdf` and returns a file you can send on (binary data in n8n) plus a few summary fields.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/markdown-to-pdf/

## Import

1. In n8n choose **Workflows > Import from File** and pick `convert-markdown-to-pdf.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-markdown-to-pdf.json`](../../sample-requests/convert-markdown-to-pdf.json).
3. Click **Test workflow**.

Set `content_format` to `html` or `text` for other input, and `format` to `docx` or `both`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/markdown-to-pdf/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
