# Convert Markdown to PDF in Make

A Make scenario blueprint that converts Markdown, simple HTML or plain text (up to 200 KB) into a paginated PDF and/or Word file. Headings, lists, tables and code blocks are kept. It calls the All AI Data API tool `markdown_to_pdf` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/markdown-to-pdf/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `convert-markdown-to-pdf.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-markdown-to-pdf.json`](../../sample-requests/convert-markdown-to-pdf.json).
3. Run once. Module 2 sets the variables: `file_name`, `file`, `title`, `blocks`, `billing_mode`, `credits_remaining`.

Set `content_format` to `html` or `text` for other input, and `format` to `docx` or `both`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/markdown-to-pdf/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
