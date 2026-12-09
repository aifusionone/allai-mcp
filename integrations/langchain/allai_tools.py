"""LangChain tools for the All AI Data API (ten task APIs, one HTTP call each).

    create_invoice_pdf, convert_markdown_to_pdf, validate_email_addresses, convert_csv_to_excel,
    generate_qr_code, validate_iban, validate_phone_numbers, convert_html_to_markdown,
    convert_yaml_to_json, generate_barcode

Without an API key the calls use the free trial (3 per network per day, shared across tools).
With ALLAI_API_KEY set (an ak_live_ key from a credit pack) each call costs 5 to 20 credits
(1 credit = $0.001). Failed or empty calls are not charged. Files are saved to ALLAI_OUT_DIR (default: current folder).
"""
from __future__ import annotations

import base64
import os
import pathlib
from typing import Any, Dict, List, Literal, Optional

import requests
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

API = "https://allai-api.allaihq.workers.dev"
BUY = "https://allaiforms.com/api-tools/"


def call_api(tool: str, payload: dict, page: str, api_key: Optional[str] = None, out_dir: Optional[str] = None, timeout: int = 60) -> dict:
    """POST one tool call. Returns a compact dict: saved file paths, the tool result and billing info."""
    key = api_key if api_key is not None else os.environ.get("ALLAI_API_KEY", "")
    headers = {"Content-Type": "application/json", "X-Allai-Source": "langchain", "User-Agent": "allai-langchain-tools/2.0"}
    if key:
        headers["Authorization"] = "Bearer " + key
    body = {k: v for k, v in payload.items() if v is not None}
    r = requests.post("%s/v1/tools/%s?ref=langchain" % (API, tool), json=body, headers=headers, timeout=timeout)
    try:
        data = r.json()
    except ValueError:
        return {"error": "http_%s" % r.status_code, "message": "non-JSON response"}
    if r.status_code == 402:
        return {"error": "payment_required", "message": "Free trial used up for today. Buy credits at %s%s/ and set ALLAI_API_KEY. Failed calls are never charged." % (BUY, page)}
    if r.status_code != 200:
        return {"error": data.get("error", "http_%s" % r.status_code), "message": str(data.get("message") or data.get("detail") or data)[:300]}
    saved = []
    folder = pathlib.Path(out_dir or os.environ.get("ALLAI_OUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    for f in data.get("files") or []:
        if f.get("base64"):
            p = folder / pathlib.Path(f.get("name", "output")).name
            p.write_bytes(base64.b64decode(f["base64"]))
            saved.append(str(p))
    bill = data.get("billing", {})
    out = {"result": data.get("result"), "billing_mode": bill.get("mode"), "credits_charged": bill.get("credits_charged"),
           "credits_remaining": bill.get("credits_remaining"), "trial_left_today": bill.get("trial_left_today")}
    if saved:
        out["files"] = saved
    return out


# ----- input models -----
class Party(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    tax_id: Optional[str] = None


class LineItem(BaseModel):
    description: str = Field(..., description="What was sold")
    quantity: float = Field(1, description="Quantity")
    unit_price: float = Field(..., description="Price per unit in the invoice currency")
    tax_rate: Optional[float] = Field(None, description="Tax percent for this line (overrides the default)")
    discount: Optional[float] = Field(None, description="Discount amount for this line")


class InvoiceInput(BaseModel):
    items: List[LineItem] = Field(..., description="Line items (at least one)")
    kind: Literal["invoice", "quote"] = "invoice"
    number: Optional[str] = Field(None, description="Invoice or quote number, e.g. INV-1001")
    issue_date: Optional[str] = None
    due_date: Optional[str] = Field(None, description="Due date (invoice) or valid-until date (quote)")
    currency: str = Field("USD", description="ISO 4217 code")
    seller: Optional[Party] = None
    buyer: Optional[Party] = None
    tax_rate: Optional[float] = Field(None, description="Default tax percent for lines without their own")
    shipping: Optional[float] = None
    amount_paid: Optional[float] = None
    expected_total: Optional[float] = Field(None, description="If set, the call fails (free) unless the computed total matches to the cent")
    notes: Optional[str] = None
    terms: Optional[str] = None
    format: Literal["pdf", "docx", "both"] = "pdf"


class MarkdownInput(BaseModel):
    content: str = Field(..., description="Markdown, simple HTML or plain text (up to 200 KB)")
    content_format: Literal["markdown", "text", "html"] = "markdown"
    title: Optional[str] = None
    organization: Optional[str] = None
    format: Literal["pdf", "docx", "both"] = "pdf"


class EmailsInput(BaseModel):
    emails: List[str] = Field(..., description="1 to 10 email addresses")
    check_dns: Optional[bool] = Field(None, description="Check MX records (default true)")


class CsvInput(BaseModel):
    csv: Optional[str] = Field(None, description="CSV text (delimiter detected)")
    records: Optional[List[Dict[str, Any]]] = Field(None, description="JSON records instead of csv")
    sheet_name: Optional[str] = None
    filename: Optional[str] = Field(None, description="Output file name, e.g. orders.xlsx")


class QrInput(BaseModel):
    text: Optional[str] = Field(None, description="Text or URL to encode")
    type: Literal["text", "url", "wifi", "email", "phone", "sms", "vcard", "geo"] = "text"
    data: Optional[Dict[str, Any]] = Field(None, description="Fields for the wifi, email, phone, sms, vcard or geo presets")
    ecc: Literal["L", "M", "Q", "H"] = "M"
    format: Literal["svg", "png", "both"] = "both"


class IbanInput(BaseModel):
    ibans: List[str] = Field(..., description="1 to 50 IBANs (spaces allowed)")
    bic: Optional[str] = Field(None, description="Optional BIC to check against the first IBAN's bank")


class PhoneInput(BaseModel):
    numbers: List[str] = Field(..., description="Up to 500 phone numbers in any common format")
    default_country: Optional[str] = Field(None, description="ISO alpha-2 country for numbers without a + prefix, e.g. US")


class HtmlInput(BaseModel):
    html: str = Field(..., description="The HTML (up to 6,000 characters)")
    base_url: Optional[str] = Field(None, description="Resolve relative links against this URL")
    keep_nav: Optional[bool] = Field(None, description="Keep nav, header, footer and aside content (default false)")


class YamlInput(BaseModel):
    model_config = {"populate_by_name": True}
    direction: Literal["yaml_to_json", "json_to_yaml", "validate_yaml"]
    yaml: Optional[str] = Field(None, description="YAML text (for yaml_to_json and validate_yaml)")
    json_text: Optional[str] = Field(None, alias="json", description="JSON text (for json_to_yaml)")
    indent: Optional[int] = None
    sort_keys: Optional[bool] = None


class BarcodeInput(BaseModel):
    value: str = Field(..., description="Content to encode. EAN-13: 12 or 13 digits; EAN-8: 7 or 8; UPC-A: 11 or 12.")
    symbology: Literal["code128", "ean13", "ean8", "upca"] = "code128"
    height: Optional[int] = None
    show_text: Optional[bool] = None
    format: Literal["svg", "png", "both"] = "both"


def _make(name: str, tool: str, page: str, model, description: str) -> StructuredTool:
    def run(**kwargs) -> dict:
        payload = model(**kwargs).model_dump(exclude_none=True, by_alias=True)
        return call_api(tool, payload, page)
    return StructuredTool.from_function(func=run, name=name, description=description, args_schema=model)


create_invoice_pdf = _make("create_invoice_pdf", "invoice_quote_pdf", "invoice-quote-pdf", InvoiceInput,
    "Create an invoice or price quote PDF from line items (20 credits). Totals are computed server-side. Returns the saved file path and totals.")
convert_markdown_to_pdf = _make("convert_markdown_to_pdf", "markdown_to_pdf", "markdown-to-pdf", MarkdownInput,
    "Convert Markdown, simple HTML or text to a PDF and/or Word file (10 credits). Returns the saved file path.")
validate_email_addresses = _make("validate_email_addresses", "email_validate", "email-validate", EmailsInput,
    "Check 1 to 10 email addresses for syntax, MX records, disposable domains, role accounts and typos (5 credits). Never contacts the mailbox.")
convert_csv_to_excel = _make("convert_csv_to_excel", "csv_to_xlsx", "csv-to-xlsx", CsvInput,
    "Convert CSV text or JSON records to a real .xlsx workbook; leading zeros stay text and nothing becomes a formula (10 credits).")
generate_qr_code = _make("generate_qr_code", "qr_code", "qr-code", QrInput,
    "Generate a QR code as SVG and/or PNG from text, a URL, or a wifi/email/phone/sms/vcard/geo preset (5 credits).")
validate_iban = _make("validate_iban", "iban_validate", "iban-validate", IbanInput,
    "Validate 1 to 50 IBANs: format, mod-97 check digits, SEPA flag, bank code and bank name/BIC where known (5 credits).")
validate_phone_numbers = _make("validate_phone_numbers", "phone_format_check", "phone-format-check", PhoneInput,
    "Validate up to 500 phone numbers and return E.164, national and international formats and problems found (5 credits). Never calls the number.")
convert_html_to_markdown = _make("convert_html_to_markdown", "html_to_markdown", "html-to-markdown", HtmlInput,
    "Convert HTML (up to 6,000 characters) to clean Markdown, dropping nav and footers (10 credits).")
convert_yaml_to_json = _make("convert_yaml_to_json", "yaml_json_convert", "yaml-json-convert", YamlInput,
    "Convert YAML to JSON, JSON to YAML, or validate YAML, with warnings (10 credits).")
generate_barcode = _make("generate_barcode", "barcode", "barcode", BarcodeInput,
    "Generate a Code 128, EAN-13, EAN-8 or UPC-A barcode as SVG and/or PNG (5 credits).")

ALL_TOOLS = [create_invoice_pdf, convert_markdown_to_pdf, validate_email_addresses, convert_csv_to_excel, generate_qr_code,
             validate_iban, validate_phone_numbers, convert_html_to_markdown, convert_yaml_to_json, generate_barcode]
