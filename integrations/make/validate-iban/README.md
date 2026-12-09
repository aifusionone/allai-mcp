# Validate IBANs in Make

A Make scenario blueprint that validates one IBAN or up to 50 per call: country format and length, mod-97 check digits, SEPA flag, the printed form with spaces, the bank code and account split, and the bank name and BIC where known. It calls the All AI Data API tool `iban_validate` with an HTTP request and maps the result to variables you can use in the next module.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave the `X-Api-Key` header value empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/iban-validate/

## Import

1. Create a scenario, open the **...** menu and choose **Import Blueprint**, then pick `validate-iban.make-blueprint.json`.
2. In module 1 (**HTTP > Make a request**) edit the JSON body. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/validate-iban.json`](../../sample-requests/validate-iban.json).
3. Run once. Module 2 sets the variables: `checked`, `valid`, `invalid`, `billing_mode`, `credits_remaining`.

Pass `iban` for one number or `ibans` for a list. Add `bic` to check a BIC against the bank.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/iban-validate/. The key is shown on the page right after checkout. Paste it as the value of the `X-Api-Key` header in module 1.

The blueprint was checked by replaying module 1 exactly as written against the live API and resolving every module 2 path. It has not been imported into a Make account, so check the module versions after import.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
