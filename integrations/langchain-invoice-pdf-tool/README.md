# Create an invoice PDF with a LangChain tool

A LangChain tool (`create_invoice_pdf`) that lets an agent turn line items into an invoice or quote PDF using the All AI Data API tool `invoice_quote_pdf`. The API does the math in integer cents, so the agent never has to add up totals itself. The tool saves the PDF and returns the path plus subtotal, tax, total and balance due.

- **Price:** 20 credits ($0.02) per document. Failed calls are free. No subscription.
- **Free trial:** without `ALLAI_API_KEY` it uses the keyless trial (3 calls per network per day).
- **Try it in a browser first:** https://allaiforms.com/api-tools/invoice-quote-pdf/

## Install

```bash
pip install -r requirements.txt   # langchain-core, requests, pydantic
export ALLAI_API_KEY=ak_live_...   # optional; omit for the free trial
python example.py
```

## Use with an agent

```python
from allai_invoice_tool import create_invoice_pdf

tools = [create_invoice_pdf]
llm_with_tools = llm.bind_tools(tools)          # any LangChain chat model
# or: create_react_agent(llm, tools) in LangGraph
```

Direct call:

```python
create_invoice_pdf.invoke({
    "number": "INV-1001",
    "seller": {"name": "Example Studio LLC"},
    "buyer": {"name": "Acme Co"},
    "items": [{"description": "Website design", "quantity": 1, "unit_price": 1200}],
    "tax_rate": 8.25,
})
```

When the free trial is used up the tool returns `{"error": "payment_required", ...}` with the link to buy credits. Starter is $0.99 for 1,200 credits (about 60 invoices); the key is shown on the page right after checkout.

Full schema: [OpenAPI spec](https://allaiforms.com/api-tools/openapi.json).

## Tested

`python example.py` against the live API on 2026-12-08: HTTP 200, PDF saved, total 1493.85, 20 credits charged. The no-key path was checked against a local mock (no Authorization header is sent, so the API uses the free trial).

Operated by All AI LLC. Documents are drafts built from the data you supply, not tax or legal advice. Contact ops@allaiforms.com.
