# Convert HTML to Markdown in n8n

An n8n workflow that converts HTML (up to 6,000 characters per call) to clean Markdown. Headings, lists, links, tables and code blocks are kept, nav and footer content is dropped, and relative links resolve against a base URL. It calls the All AI Data API tool `html_to_markdown` and returns the result JSON plus a few summary fields.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/html-to-markdown/

## Import

1. In n8n choose **Workflows > Import from File** and pick `convert-html-to-markdown.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-html-to-markdown.json`](../../sample-requests/convert-html-to-markdown.json).
3. Click **Test workflow**.

Options: `heading_style`, `bullet`, `emphasis`, `link_style`, `keep_nav`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/html-to-markdown/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
