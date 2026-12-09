"""Run: pip install langchain-core requests && python example.py
Uses the free trial unless ALLAI_API_KEY is set."""
import json, pathlib
from allai_invoice_tool import create_invoice_pdf

sample = json.loads((pathlib.Path(__file__).parent.parent / "sample-invoice.json").read_text())
sample.pop("format", None)
print(create_invoice_pdf.invoke(sample))
