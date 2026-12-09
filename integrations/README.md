# Integrations for the All AI Data API

Ready-to-import integrations for ten task APIs. Each task is one HTTP call to the All AI Data API: no subscription, a keyless free trial of 3 calls per network per day, then one-time prepaid credits (1 credit = $0.001; Starter is $0.99 for 1,200 credits).

| Task | n8n workflow | Make blueprint | API tool | Price per call |
| --- | --- | --- | --- | --- |
| Create an invoice PDF | [create-invoice-pdf](n8n/create-invoice-pdf/) | [create-invoice-pdf](make/create-invoice-pdf/) | `invoice_quote_pdf` | $0.02 |
| Convert Markdown to PDF | [convert-markdown-to-pdf](n8n/convert-markdown-to-pdf/) | [convert-markdown-to-pdf](make/convert-markdown-to-pdf/) | `markdown_to_pdf` | $0.01 |
| Validate email addresses | [validate-email-addresses](n8n/validate-email-addresses/) | [validate-email-addresses](make/validate-email-addresses/) | `email_validate` | $0.005 |
| Convert CSV to Excel (.xlsx) | [convert-csv-to-excel](n8n/convert-csv-to-excel/) | [convert-csv-to-excel](make/convert-csv-to-excel/) | `csv_to_xlsx` | $0.01 |
| Generate a QR code | [generate-qr-code](n8n/generate-qr-code/) | [generate-qr-code](make/generate-qr-code/) | `qr_code` | $0.005 |
| Validate IBANs | [validate-iban](n8n/validate-iban/) | [validate-iban](make/validate-iban/) | `iban_validate` | $0.005 |
| Validate and format phone numbers | [validate-phone-numbers](n8n/validate-phone-numbers/) | [validate-phone-numbers](make/validate-phone-numbers/) | `phone_format_check` | $0.005 |
| Convert HTML to Markdown | [convert-html-to-markdown](n8n/convert-html-to-markdown/) | [convert-html-to-markdown](make/convert-html-to-markdown/) | `html_to_markdown` | $0.01 |
| Convert YAML to JSON (and back) | [convert-yaml-to-json](n8n/convert-yaml-to-json/) | [convert-yaml-to-json](make/convert-yaml-to-json/) | `yaml_json_convert` | $0.01 |
| Generate a barcode | [generate-barcode](n8n/generate-barcode/) | [generate-barcode](make/generate-barcode/) | `barcode` | $0.005 |

**LangChain (Python):** [`langchain/`](langchain/) has all ten tasks as LangChain tools in one file (`allai_tools.py`).

`sample-requests/` has the request body for each task. Every task has a browser try-it page at https://allaiforms.com/api-tools/ and a small OpenAPI spec at https://allaiforms.com/api-tools/openapi.json.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
