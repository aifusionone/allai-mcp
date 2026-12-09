"""LangChain tool: create an invoice or quote PDF with the All AI Data API.

Calls POST https://allai-api.allaihq.workers.dev/v1/tools/invoice_quote_pdf.
Without an API key it uses the free trial (3 calls per network per day).
With ALLAI_API_KEY set (an ak_live_ key from a credit pack) each document costs 20 credits ($0.02).
All math is done server-side in integer cents. Failed calls are not charged.
"""
from __future__ import annotations

import base64
import os
import pathlib
from typing import List, Optional

import requests
from langchain_core.tools import tool
from pydantic import BaseModel, Field

API_URL = "https://allai-api.allaihq.workers.dev/v1/tools/invoice_quote_pdf?ref=langchain"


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
    kind: str = Field("invoice", description="'invoice' or 'quote'")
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


def create_invoice_pdf_raw(payload: dict, api_key: Optional[str] = None, out_dir: str = ".", timeout: int = 60) -> dict:
    """Call the API and save the PDF. Returns totals, the saved path and credit info."""
    key = api_key if api_key is not None else os.environ.get("ALLAI_API_KEY", "")
    headers = {"Content-Type": "application/json", "X-Allai-Source": "langchain", "User-Agent": "allai-langchain-tool/1.0"}
    if key:
        headers["Authorization"] = "Bearer " + key
    body = {k: v for k, v in payload.items() if v is not None}
    body["format"] = "pdf"
    r = requests.post(API_URL, json=body, headers=headers, timeout=timeout)
    try:
        data = r.json()
    except ValueError:
        raise RuntimeError("All AI API returned HTTP %s with a non-JSON body" % r.status_code)
    if r.status_code == 402:
        return {"error": "payment_required", "message": "Free trial used up for today. Buy credits at https://allaiforms.com/api-tools/invoice-quote-pdf/ and set ALLAI_API_KEY."}
    if r.status_code != 200:
        return {"error": data.get("error", "http_%s" % r.status_code), "message": data.get("message") or data.get("detail") or str(data)[:300]}
    saved = []
    for f in data.get("files", []):
        if f.get("base64"):
            p = pathlib.Path(out_dir) / f.get("name", "invoice.pdf")
            p.write_bytes(base64.b64decode(f["base64"]))
            saved.append(str(p))
    res = data.get("result", {})
    bill = data.get("billing", {})
    return {"files": saved, "number": res.get("number"), "subtotal": res.get("subtotal"), "tax": res.get("tax"),
            "total": res.get("total"), "balance_due": res.get("balance_due"), "currency": res.get("currency"),
            "billing_mode": bill.get("mode"), "credits_charged": bill.get("credits_charged"),
            "credits_remaining": bill.get("credits_remaining"), "trial_left_today": bill.get("trial_left_today")}


@tool("create_invoice_pdf", args_schema=InvoiceInput)
def create_invoice_pdf(**kwargs) -> dict:
    """Create an invoice or price quote PDF from line items. Returns the saved PDF path and the computed totals (subtotal, tax, total, balance_due)."""
    payload = InvoiceInput(**kwargs).model_dump(exclude_none=True)
    return create_invoice_pdf_raw(payload)
