# Validate email addresses in Make

A Make scenario blueprint that checks 1 to 10 email addresses per call for syntax, domain MX records, disposable inboxes, role accounts and typos (gmial.com to gmail.com). It never contacts the mailbox. It calls the All AI Data API tool `email_validate` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/email-validate/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `validate-email-addresses.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/validate-email-addresses.json`](../../sample-requests/validate-email-addresses.json).
3. Run once. Module 2 sets the variables: `checked`, `valid`, `invalid`, `risky`, `billing_mode`, `credits_remaining`.

Each address gets `status` valid, invalid, risky or unknown with `reasons`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/email-validate/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
