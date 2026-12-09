"""Run every task once with the sample request bodies.
    pip install -r requirements.txt && python example.py
Uses the free trial unless ALLAI_API_KEY is set (the trial allows 3 calls a day, so set a key to run all ten)."""
import json, pathlib, sys
import allai_tools as t

SAMPLES = pathlib.Path(__file__).resolve().parent.parent / "sample-requests"
ONLY = set(sys.argv[1:])
for tool in t.ALL_TOOLS:
    slug = {"create_invoice_pdf": "create-invoice-pdf", "convert_markdown_to_pdf": "convert-markdown-to-pdf", "validate_email_addresses": "validate-email-addresses",
            "convert_csv_to_excel": "convert-csv-to-excel", "generate_qr_code": "generate-qr-code", "validate_iban": "validate-iban",
            "validate_phone_numbers": "validate-phone-numbers", "convert_html_to_markdown": "convert-html-to-markdown",
            "convert_yaml_to_json": "convert-yaml-to-json", "generate_barcode": "generate-barcode"}[tool.name]
    if ONLY and tool.name not in ONLY:
        continue
    args = json.loads((SAMPLES / (slug + ".json")).read_text())
    res = tool.invoke(args)
    print(tool.name, "->", json.dumps({k: v for k, v in res.items() if k != "result"}), "| result keys:", list((res.get("result") or {}).keys())[:6])
