# Convert YAML to JSON (and back) in n8n

An n8n workflow that converts YAML to JSON, JSON to YAML, or just validates YAML (up to 35,000 characters), and returns warnings with the result. It calls the All AI Data API tool `yaml_json_convert` and returns the result JSON plus a few summary fields.

- **Price:** 10 credits ($0.01) per successful call. Failed or empty calls are free. No subscription.
- **Free trial:** leave `api_key` empty (3 calls per network per day, shared across tools).
- **Try it in a browser first:** https://allaiforms.com/api-tools/yaml-json-convert/

## Import

1. In n8n choose **Workflows > Import from File** and pick `convert-yaml-to-json.n8n.json`.
2. Open **Request settings** and edit `request`. The fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json); a sample is in [`../../sample-requests/convert-yaml-to-json.json`](../../sample-requests/convert-yaml-to-json.json).
3. Click **Test workflow**.

`direction` is `yaml_to_json`, `json_to_yaml` or `validate_yaml`. Options: `indent`, `sort_keys`.

## Using a key

Buy a credit pack (Starter is $0.99 for 1,200 credits) at https://allaiforms.com/api-tools/yaml-json-convert/. The key is shown on the page right after checkout. Paste it into `api_key`.

Calls from this workflow are sent with `?ref=n8n`, which only tells the API which integration is being used.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
