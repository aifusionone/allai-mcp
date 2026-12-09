# Convert HTML to Markdown in Make

A Make scenario blueprint that converts HTML (up to 6,000 characters per call) to clean Markdown. Headings, lists, links, tables and code blocks are kept, nav and footer content is dropped, and relative links resolve against a base URL. It calls the All AI Data API tool `html_to_markdown` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/html-to-markdown/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `convert-html-to-markdown.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-html-to-markdown.json`](../../sample-requests/convert-html-to-markdown.json).
3. Run once. Module 2 sets the variables: `markdown`, `characters`, `billing_mode`, `credits_remaining`.

Options: `heading_style`, `bullet`, `emphasis`, `link_style`, `keep_nav`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/html-to-markdown/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
