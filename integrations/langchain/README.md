# LangChain tools for the All AI Data API

Ten ready-made LangChain tools in one file, `allai_tools.py`. Each is one HTTP call to the All AI Data API: no subscription, a keyless free trial of 3 calls per network per day, then one-time prepaid credits (1 credit = $0.001; Starter is $0.99 for 1,200 credits). Failed or empty calls are not charged.

| Tool | What it does | Price per call | Try it in a browser |
| --- | --- | --- | --- |
| `create_invoice_pdf` | Line items to an invoice or quote PDF, math done server-side | 20 credits ($0.02) | [page](https://allaiforms.com/api-tools/invoice-quote-pdf/) |
| `convert_markdown_to_pdf` | Markdown, HTML or text to PDF and/or Word | 10 ($0.01) | [page](https://allaiforms.com/api-tools/markdown-to-pdf/) |
| `validate_email_addresses` | Syntax, MX, disposable, role accounts, typos (1 to 10 per call) | 5 ($0.005) | [page](https://allaiforms.com/api-tools/email-validate/) |
| `convert_csv_to_excel` | CSV or JSON records to a real .xlsx | 10 ($0.01) | [page](https://allaiforms.com/api-tools/csv-to-xlsx/) |
| `generate_qr_code` | QR code as SVG and PNG, with Wi-Fi, vCard and other presets | 5 ($0.005) | [page](https://allaiforms.com/api-tools/qr-code/) |
| `validate_iban` | IBAN format, check digits, SEPA flag, bank and BIC (up to 50) | 5 ($0.005) | [page](https://allaiforms.com/api-tools/iban-validate/) |
| `validate_phone_numbers` | E.164, national and international formats (up to 500) | 5 ($0.005) | [page](https://allaiforms.com/api-tools/phone-format-check/) |
| `convert_html_to_markdown` | HTML to clean Markdown | 10 ($0.01) | [page](https://allaiforms.com/api-tools/html-to-markdown/) |
| `convert_yaml_to_json` | YAML to JSON, JSON to YAML, or validate YAML | 10 ($0.01) | [page](https://allaiforms.com/api-tools/yaml-json-convert/) |
| `generate_barcode` | Code 128, EAN-13, EAN-8, UPC-A as SVG and PNG | 5 ($0.005) | [page](https://allaiforms.com/api-tools/barcode/) |

## Install and run

```bash
pip install -r requirements.txt     # langchain-core, requests, pydantic
export ALLAI_API_KEY=ak_live_...    # optional; leave unset to use the free trial
export ALLAI_OUT_DIR=./out          # optional; where PDFs, xlsx and images are saved
python example.py                   # runs every task with the sample request bodies
python example.py validate_iban     # or just one
```

## Use with an agent

```python
from allai_tools import ALL_TOOLS, create_invoice_pdf, validate_iban

llm_with_tools = llm.bind_tools(ALL_TOOLS)           # any LangChain chat model
# or in LangGraph: create_react_agent(llm, [create_invoice_pdf, validate_iban])

validate_iban.invoke({"ibans": ["DE89 3704 0044 0532 0130 00"]})
```

Every tool returns `{"result": ..., "files": [...], "billing_mode": ..., "credits_remaining": ...}`. When the free trial is used up it returns `{"error": "payment_required", "message": "..."}` with the link to buy credits; the key is shown on the page right after checkout. Calls are sent with `?ref=langchain`, which only tells the API which integration is being used.

Request fields are in the [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json).

## Tested

`python example.py` against the live API on 2026-12-08 with an internal key: all ten tools returned HTTP 200 and the right credits were charged; the PDF, xlsx, SVG and PNG files were saved and opened as valid files. With the free trial used up, the tool returned the `payment_required` message above.

Operated by All AI LLC. Results are drafts built from the data you supply, not legal, tax or financial advice. Contact ops@allaiforms.com.
