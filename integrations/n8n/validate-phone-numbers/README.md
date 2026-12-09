# Validate and format phone numbers in n8n

An n8n workflow that validates up to 500 phone numbers per call in any common format and returns validity, problems found, country, and the E.164, national and international forms. It checks the number plan only and never calls or texts the number. It calls the All AI Data API tool `phone_format_check` and returns the result JSON plus a few summary fields.

- **Price:** 5 credits ($0.005) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/phone-format-check/

## Import

1. In n8n choose **Workflows > Import from File** and pick `validate-phone-numbers.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/validate-phone-numbers.json`](../../sample-requests/validate-phone-numbers.json).
3. Click **Test workflow**.

Give `default_country` (for example US) for numbers without a + prefix. Pass `number` for one or `numbers` for a list.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/phone-format-check/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
