# Validate IBANs in n8n

An n8n workflow that validates one IBAN or up to 50 per call: country format and length, mod-97 check digits, SEPA flag, the printed form with spaces, the bank code and account split, and the bank name and BIC where known. It calls the All AI Data API tool `iban_validate` and returns the result JSON plus a few summary fields.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/iban-validate/

## Import

1. In n8n choose **Workflows > Import from File** and pick `validate-iban.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/validate-iban.json`](../../sample-requests/validate-iban.json).
3. Click **Test workflow**.

Pass `iban` for one number or `ibans` for a list. Add `bic` to check a BIC against the bank.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/iban-validate/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
