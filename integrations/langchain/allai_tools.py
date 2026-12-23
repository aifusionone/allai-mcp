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
import binascii
import os
import pathlib
import time
from typing import Any, Dict, List, Literal, Optional, Tuple, Type

import requests
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field, model_validator

API = "https://allai-api.allaihq.workers.dev"
BUY = "https://allaiforms.com/api-tools/"
RETRYABLE_STATUS_CODES = frozenset({429, 502, 503, 504})

_SESSION = requests.Session()


def _safe_filename(name: Any, fallback_index: int) -> str:
    """Return a safe single-component filename, preventing path traversal or empty names."""
    raw = str(name or "").strip().replace("\\", "/")
    candidate = pathlib.Path(raw).name if raw else ""
    if candidate in ("", ".", ".."):
        return f"output-{fallback_index}"
    return candidate


def _api_base(api_url: Optional[str] = None) -> str:
    base = api_url or os.environ.get("ALLAI_API_URL") or API
    return base.rstrip("/")


def call_api(
    tool: str,
    payload: dict,
    page: str,
    api_key: Optional[str] = None,
    out_dir: Optional[str] = None,
    timeout: int = 60,
    max_retries: int = 2,
    backoff_seconds: float = 0.5,
    api_url: Optional[str] = None,
    session: Optional[requests.Session] = None,
) -> dict:
    """POST one tool call. Returns a compact dict: saved file paths, the tool result and billing info."""
    if timeout <= 0:
        return {"error": "invalid_timeout", "message": "timeout must be greater than 0"}
    if max_retries < 0:
        max_retries = 0

    key = api_key if api_key is not None else os.environ.get("ALLAI_API_KEY", "")
    headers = {
        "Content-Type": "application/json",
        "X-Allai-Source": "langchain",
        "User-Agent": "allai-langchain-tools/2.1",
    }
    if key:
        headers["Authorization"] = "Bearer " + key

    body = {k: v for k, v in payload.items() if v is not None}
    url = f"{_api_base(api_url)}/v1/tools/{tool}?ref=langchain"
    http = session or _SESSION

    r: Optional[requests.Response] = None
    last_exc: Optional[Exception] = None
    for attempt in range(max_retries + 1):
        try:
            r = http.post(url, json=body, headers=headers, timeout=timeout)
            last_exc = None
        except requests.Timeout as exc:
            last_exc = exc
            if attempt < max_retries:
                time.sleep(backoff_seconds * (2 ** attempt))
                continue
            return {"error": "timeout", "message": f"Request timed out after {timeout}s"}
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < max_retries:
                time.sleep(backoff_seconds * (2 ** attempt))
                continue
            return {"error": "network_error", "message": str(exc)[:300]}

        if r.status_code in RETRYABLE_STATUS_CODES and attempt < max_retries:
            time.sleep(backoff_seconds * (2 ** attempt))
            continue
        break

    if r is None:
        return {"error": "network_error", "message": str(last_exc or "unknown error")[:300]}

    try:
        data = r.json()
    except ValueError:
        return {"error": f"http_{r.status_code}", "message": "non-JSON response"}

    if r.status_code == 402:
        return {
            "error": "payment_required",
            "message": (
                f"Free trial used up for today. Buy credits at {BUY}{page}/ "
                "and set ALLAI_API_KEY. Failed calls are never charged."
            ),
        }

    if not isinstance(data, dict):
        if r.status_code != 200:
            return {"error": f"http_{r.status_code}", "message": str(data)[:300]}
        return {"result": data}

    if r.status_code != 200:
        return {
            "error": data.get("error", f"http_{r.status_code}"),
            "message": str(data.get("message") or data.get("detail") or data)[:300],
        }

    saved: List[str] = []
    file_errors: List[str] = []
    files_payload = data.get("files") or []
    if files_payload:
        folder = pathlib.Path(out_dir or os.environ.get("ALLAI_OUT_DIR", "."))
        folder.mkdir(parents=True, exist_ok=True)
        for idx, f in enumerate(files_payload, start=1):
            if not isinstance(f, dict) or not f.get("base64"):
                continue
            filename = _safe_filename(f.get("name"), idx)
            try:
                raw_bytes = base64.b64decode(f["base64"], validate=True)
            except (binascii.Error, ValueError) as exc:
                file_errors.append(f"{filename}: invalid base64 ({exc})")
                continue
            p = folder / filename
            p.write_bytes(raw_bytes)
            saved.append(str(p))

    bill = data.get("billing") if isinstance(data.get("billing"), dict) else {}
    out: Dict[str, Any] = {
        "result": data.get("result"),
        "billing_mode": bill.get("mode"),
        "credits_charged": bill.get("credits_charged"),
        "credits_remaining": bill.get("credits_remaining"),
        "trial_left_today": bill.get("trial_left_today"),
    }
    if saved:
        out["files"] = saved
    if file_errors:
        out["file_errors"] = file_errors
    return out


# ----- input models -----
class Party(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    tax_id: Optional[str] = None


class LineItem(BaseModel):
    description: str = Field(..., min_length=1, description="What was sold")
    quantity: float = Field(1, description="Quantity")
    unit_price: float = Field(..., description="Price per unit in the invoice currency")
    tax_rate: Optional[float] = Field(None, description="Tax percent for this line (overrides the default)")
    discount: Optional[float] = Field(None, description="Discount amount for this line")


class InvoiceInput(BaseModel):
    items: List[LineItem] = Field(..., min_length=1, description="Line items (at least one)")
    kind: Literal["invoice", "quote"] = "invoice"
    number: Optional[str] = Field(None, description="Invoice or quote number, e.g. INV-1001")
    issue_date: Optional[str] = None
    due_date: Optional[str] = Field(None, description="Due date (invoice) or valid-until date (quote)")
    currency: str = Field("USD", description="ISO 4217 code")
    seller: Optional[Party] = None
    buyer: Optional[Party] = None
    tax_rate: Optional[float] = Field(None, description="Default tax percent for lines without their own")
    discount: Optional[float] = Field(None, description="Invoice-level discount amount")
    shipping: Optional[float] = None
    amount_paid: Optional[float] = None
    expected_total: Optional[float] = Field(
        None,
        description="If set, the call fails (free) unless the computed total matches to the cent",
    )
    notes: Optional[str] = None
    terms: Optional[str] = None
    payment_instructions: Optional[str] = Field(None, description="Payment instructions shown on the document")
    brand: Optional[Dict[str, Any]] = Field(None, description="Optional branding options (accent color, logo, etc.)")
    format: Literal["pdf", "docx", "both"] = "pdf"


class MarkdownInput(BaseModel):
    content: str = Field(..., min_length=1, description="Markdown, simple HTML or plain text (up to 200 KB)")
    content_format: Literal["markdown", "text", "html"] = "markdown"
    title: Optional[str] = None
    organization: Optional[str] = None
    format: Literal["pdf", "docx", "both"] = "pdf"


class EmailsInput(BaseModel):
    emails: List[str] = Field(..., min_length=1, max_length=10, description="1 to 10 email addresses")
    check_dns: Optional[bool] = Field(None, description="Check MX records (default true)")


class CsvInput(BaseModel):
    csv: Optional[str] = Field(None, description="CSV text (delimiter detected)")
    rows: Optional[List[List[Any]]] = Field(None, description="2D array of rows instead of csv")
    records: Optional[List[Dict[str, Any]]] = Field(None, description="JSON records instead of csv")
    sheets: Optional[List[Dict[str, Any]]] = Field(None, description="Multiple sheets definition")
    sheet_name: Optional[str] = None
    delimiter: Optional[str] = Field(None, description="Explicit CSV delimiter")
    header: Optional[bool] = Field(None, description="Whether the first row is a header")
    infer_types: Optional[bool] = Field(None, description="Infer numeric/boolean types where safe")
    filename: Optional[str] = Field(None, description="Output file name, e.g. orders.xlsx")

    @model_validator(mode="after")
    def _require_input_data(self) -> "CsvInput":
        if not any(v is not None for v in (self.csv, self.rows, self.records, self.sheets)):
            raise ValueError("Provide at least one of: csv, rows, records, or sheets")
        return self


class QrInput(BaseModel):
    text: Optional[str] = Field(None, description="Text or URL to encode")
    type: Literal["text", "url", "wifi", "email", "phone", "sms", "vcard", "geo"] = "text"
    data: Optional[Dict[str, Any]] = Field(None, description="Fields for the wifi, email, phone, sms, vcard or geo presets")
    ecc: Literal["L", "M", "Q", "H"] = "M"
    scale: Optional[int] = Field(None, ge=1, description="Module pixel scale")
    margin: Optional[int] = Field(None, ge=0, description="Quiet-zone margin")
    dark: Optional[str] = Field(None, description="Foreground color (hex)")
    light: Optional[str] = Field(None, description="Background color (hex)")
    format: Literal["svg", "png", "both"] = "both"

    @model_validator(mode="after")
    def _require_text_or_data(self) -> "QrInput":
        if not self.text and not self.data:
            raise ValueError("Provide either text or data for QR code generation")
        return self


class IbanInput(BaseModel):
    ibans: List[str] = Field(..., min_length=1, max_length=50, description="1 to 50 IBANs (spaces allowed)")
    bic: Optional[str] = Field(None, description="Optional BIC to check against the first IBAN's bank")


class PhoneInput(BaseModel):
    numbers: List[str] = Field(..., min_length=1, max_length=500, description="Up to 500 phone numbers in any common format")
    default_country: Optional[str] = Field(None, description="ISO alpha-2 country for numbers without a + prefix, e.g. US")


class HtmlInput(BaseModel):
    html: str = Field(..., min_length=1, max_length=6000, description="The HTML (up to 6,000 characters)")
    heading_style: Optional[str] = None
    bullet: Optional[str] = None
    emphasis: Optional[str] = None
    link_style: Optional[str] = None
    base_url: Optional[str] = Field(None, description="Resolve relative links against this URL")
    keep_nav: Optional[bool] = Field(None, description="Keep nav, header, footer and aside content (default false)")


class YamlInput(BaseModel):
    model_config = {"populate_by_name": True}
    direction: Literal["yaml_to_json", "json_to_yaml", "validate_yaml"]
    yaml: Optional[str] = Field(None, description="YAML text (for yaml_to_json and validate_yaml)")
    json_text: Optional[str] = Field(None, alias="json", description="JSON text (for json_to_yaml)")
    indent: Optional[int] = Field(None, ge=0, le=8)
    sort_keys: Optional[bool] = None

    @model_validator(mode="after")
    def _require_direction_payload(self) -> "YamlInput":
        if self.direction in ("yaml_to_json", "validate_yaml") and not self.yaml:
            raise ValueError(f"yaml is required when direction is {self.direction}")
        if self.direction == "json_to_yaml" and not self.json_text:
            raise ValueError("json (json_text) is required when direction is json_to_yaml")
        return self


class BarcodeInput(BaseModel):
    value: str = Field(..., min_length=1, description="Content to encode. EAN-13: 12 or 13 digits; EAN-8: 7 or 8; UPC-A: 11 or 12.")
    symbology: Literal["code128", "ean13", "ean8", "upca"] = "code128"
    module_width: Optional[int] = Field(None, ge=1)
    height: Optional[int] = Field(None, ge=1)
    show_text: Optional[bool] = None
    dark: Optional[str] = None
    light: Optional[str] = None
    format: Literal["svg", "png", "both"] = "both"


# Single source of truth for tool definitions and sample-request slugs:
# (langchain_name, api_tool_id, page_slug, sample_slug, input_model, description)
TOOL_SPECS: Tuple[Tuple[str, str, str, str, Type[BaseModel], str], ...] = (
    (
        "create_invoice_pdf",
        "invoice_quote_pdf",
        "invoice-quote-pdf",
        "create-invoice-pdf",
        InvoiceInput,
        "Create an invoice or price quote PDF from line items (20 credits). Totals are computed server-side. Returns the saved file path and totals.",
    ),
    (
        "convert_markdown_to_pdf",
        "markdown_to_pdf",
        "markdown-to-pdf",
        "convert-markdown-to-pdf",
        MarkdownInput,
        "Convert Markdown, simple HTML or text to a PDF and/or Word file (10 credits). Returns the saved file path.",
    ),
    (
        "validate_email_addresses",
        "email_validate",
        "email-validate",
        "validate-email-addresses",
        EmailsInput,
        "Check 1 to 10 email addresses for syntax, MX records, disposable domains, role accounts and typos (5 credits). Never contacts the mailbox.",
    ),
    (
        "convert_csv_to_excel",
        "csv_to_xlsx",
        "csv-to-xlsx",
        "convert-csv-to-excel",
        CsvInput,
        "Convert CSV text or JSON records to a real .xlsx workbook; leading zeros stay text and nothing becomes a formula (10 credits).",
    ),
    (
        "generate_qr_code",
        "qr_code",
        "qr-code",
        "generate-qr-code",
        QrInput,
        "Generate a QR code as SVG and/or PNG from text, a URL, or a wifi/email/phone/sms/vcard/geo preset (5 credits).",
    ),
    (
        "validate_iban",
        "iban_validate",
        "iban-validate",
        "validate-iban",
        IbanInput,
        "Validate 1 to 50 IBANs: format, mod-97 check digits, SEPA flag, bank code and bank name/BIC where known (5 credits).",
    ),
    (
        "validate_phone_numbers",
        "phone_format_check",
        "phone-format-check",
        "validate-phone-numbers",
        PhoneInput,
        "Validate up to 500 phone numbers and return E.164, national and international formats and problems found (5 credits). Never calls the number.",
    ),
    (
        "convert_html_to_markdown",
        "html_to_markdown",
        "html-to-markdown",
        "convert-html-to-markdown",
        HtmlInput,
        "Convert HTML (up to 6,000 characters) to clean Markdown, dropping nav and footers (10 credits).",
    ),
    (
        "convert_yaml_to_json",
        "yaml_json_convert",
        "yaml-json-convert",
        "convert-yaml-to-json",
        YamlInput,
        "Convert YAML to JSON, JSON to YAML, or validate YAML, with warnings (10 credits).",
    ),
    (
        "generate_barcode",
        "barcode",
        "barcode",
        "generate-barcode",
        BarcodeInput,
        "Generate a Code 128, EAN-13, EAN-8 or UPC-A barcode as SVG and/or PNG (5 credits).",
    ),
)

TOOL_SLUGS: Dict[str, str] = {name: sample_slug for name, _, _, sample_slug, _, _ in TOOL_SPECS}


def _make(name: str, tool: str, page: str, model: Type[BaseModel], description: str) -> StructuredTool:
    def run(**kwargs: Any) -> dict:
        payload = model(**kwargs).model_dump(exclude_none=True, by_alias=True)
        return call_api(tool, payload, page)

    return StructuredTool.from_function(func=run, name=name, description=description, args_schema=model)


_BUILT_TOOLS: Dict[str, StructuredTool] = {
    name: _make(name, api_tool, page, model, desc)
    for name, api_tool, page, _, model, desc in TOOL_SPECS
}

create_invoice_pdf = _BUILT_TOOLS["create_invoice_pdf"]
convert_markdown_to_pdf = _BUILT_TOOLS["convert_markdown_to_pdf"]
validate_email_addresses = _BUILT_TOOLS["validate_email_addresses"]
convert_csv_to_excel = _BUILT_TOOLS["convert_csv_to_excel"]
generate_qr_code = _BUILT_TOOLS["generate_qr_code"]
validate_iban = _BUILT_TOOLS["validate_iban"]
validate_phone_numbers = _BUILT_TOOLS["validate_phone_numbers"]
convert_html_to_markdown = _BUILT_TOOLS["convert_html_to_markdown"]
convert_yaml_to_json = _BUILT_TOOLS["convert_yaml_to_json"]
generate_barcode = _BUILT_TOOLS["generate_barcode"]

ALL_TOOLS: List[StructuredTool] = [_BUILT_TOOLS[name] for name, *_ in TOOL_SPECS]
