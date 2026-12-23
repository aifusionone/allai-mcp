"""Unit tests for allai_tools.py (offline, zero network calls)."""
from __future__ import annotations

import base64
import json
import pathlib
import sys
import tempfile
import types
import unittest
from unittest.mock import MagicMock, patch

import requests
from pydantic import ValidationError

# Allow running unit tests in minimal environments without langchain_core installed.
if "langchain_core" not in sys.modules:
    lc_mod = types.ModuleType("langchain_core")
    lc_tools = types.ModuleType("langchain_core.tools")

    class _StubStructuredTool:
        def __init__(self, func, name, description, args_schema):
            self.func = func
            self.name = name
            self.description = description
            self.args_schema = args_schema

        @classmethod
        def from_function(cls, func, name, description, args_schema):
            return cls(func, name, description, args_schema)

        def invoke(self, args):
            return self.func(**args)

    lc_tools.StructuredTool = _StubStructuredTool
    lc_mod.tools = lc_tools
    sys.modules["langchain_core"] = lc_mod
    sys.modules["langchain_core.tools"] = lc_tools

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import allai_tools as t  # noqa: E402

SAMPLES_DIR = HERE.parent / "sample-requests"


class TestSampleRequestsAndSchemas(unittest.TestCase):
    def test_all_ten_tools_registered_and_unique(self):
        self.assertEqual(len(t.ALL_TOOLS), 10)
        self.assertEqual(len(t.TOOL_SLUGS), 10)
        names = [tool.name for tool in t.ALL_TOOLS]
        self.assertEqual(len(names), len(set(names)))

    def test_all_sample_requests_validate_against_models(self):
        for name, _, _, slug, model, _ in t.TOOL_SPECS:
            sample_path = SAMPLES_DIR / f"{slug}.json"
            self.assertTrue(sample_path.exists(), f"Missing sample request for {name}: {sample_path}")
            payload = json.loads(sample_path.read_text(encoding="utf-8"))
            parsed = model(**payload)
            dumped = parsed.model_dump(exclude_none=True, by_alias=True)
            self.assertIsInstance(dumped, dict)
            self.assertGreater(len(dumped), 0)

    def test_invoice_requires_at_least_one_item(self):
        with self.assertRaises(ValidationError):
            t.InvoiceInput(items=[])

    def test_csv_requires_at_least_one_input_source(self):
        with self.assertRaises(ValidationError):
            t.CsvInput(sheet_name="Sheet1")
        ok = t.CsvInput(rows=[["a", "b"], [1, 2]])
        self.assertEqual(ok.rows, [["a", "b"], [1, 2]])

    def test_qr_requires_text_or_data(self):
        with self.assertRaises(ValidationError):
            t.QrInput(type="wifi")
        ok = t.QrInput(type="wifi", data={"ssid": "Guest"})
        self.assertEqual(ok.type, "wifi")

    def test_yaml_direction_payload_validation(self):
        with self.assertRaises(ValidationError):
            t.YamlInput(direction="yaml_to_json")
        with self.assertRaises(ValidationError):
            t.YamlInput(direction="json_to_yaml")
        ok = t.YamlInput(direction="json_to_yaml", **{"json": '{"a": 1}'})
        self.assertEqual(ok.model_dump(exclude_none=True, by_alias=True)["json"], '{"a": 1}')

    def test_email_and_iban_limits(self):
        with self.assertRaises(ValidationError):
            t.EmailsInput(emails=[])
        with self.assertRaises(ValidationError):
            t.EmailsInput(emails=[f"u{i}@example.com" for i in range(11)])
        with self.assertRaises(ValidationError):
            t.IbanInput(ibans=[])


class TestCallApi(unittest.TestCase):
    def _mock_response(self, status_code=200, json_data=None, json_raises=False):
        resp = MagicMock()
        resp.status_code = status_code
        if json_raises:
            resp.json.side_effect = ValueError("not json")
        else:
            resp.json.return_value = json_data
        return resp

    def test_safe_filename_sanitizes_traversal(self):
        self.assertEqual(t._safe_filename("../../etc/passwd", 1), "passwd")
        self.assertEqual(t._safe_filename("..", 2), "output-2")
        self.assertEqual(t._safe_filename("", 3), "output-3")
        self.assertEqual(t._safe_filename("sub\\dir\\invoice.pdf", 4), "invoice.pdf")

    def test_success_saves_files_and_returns_billing(self):
        session = MagicMock()
        raw = b"%PDF-1.4 test"
        session.post.return_value = self._mock_response(
            200,
            {
                "result": {"total": 100.0},
                "files": [{"name": "../nested/inv.pdf", "base64": base64.b64encode(raw).decode()}],
                "billing": {"mode": "trial", "credits_charged": 0, "trial_left_today": 2},
            },
        )
        with tempfile.TemporaryDirectory() as tmp:
            out = t.call_api("invoice_quote_pdf", {"items": []}, "invoice-quote-pdf", out_dir=tmp, session=session)
            self.assertEqual(out["result"], {"total": 100.0})
            self.assertEqual(out["billing_mode"], "trial")
            self.assertEqual(len(out["files"]), 1)
            saved_path = pathlib.Path(out["files"][0])
            self.assertEqual(saved_path.name, "inv.pdf")
            self.assertEqual(saved_path.read_bytes(), raw)

    def test_invalid_base64_is_reported_without_crashing(self):
        session = MagicMock()
        session.post.return_value = self._mock_response(
            200,
            {"result": {"ok": True}, "files": [{"name": "bad.pdf", "base64": "!!!not-base64!!!"}]},
        )
        with tempfile.TemporaryDirectory() as tmp:
            out = t.call_api("markdown_to_pdf", {"content": "# hi"}, "markdown-to-pdf", out_dir=tmp, session=session)
            self.assertEqual(out["result"], {"ok": True})
            self.assertIn("file_errors", out)

    def test_402_returns_payment_required(self):
        session = MagicMock()
        session.post.return_value = self._mock_response(402, {"error": "payment_required"})
        out = t.call_api("qr_code", {"text": "hi"}, "qr-code", session=session)
        self.assertEqual(out["error"], "payment_required")
        self.assertIn("qr-code", out["message"])

    def test_retries_on_503_then_succeeds(self):
        session = MagicMock()
        session.post.side_effect = [
            self._mock_response(503, {"error": "unavailable"}),
            self._mock_response(200, {"result": {"ok": True}, "billing": {"mode": "credits"}}),
        ]
        with patch.object(t.time, "sleep"):
            out = t.call_api("qr_code", {"text": "hi"}, "qr-code", max_retries=2, backoff_seconds=0.01, session=session)
        self.assertEqual(out["result"], {"ok": True})
        self.assertEqual(session.post.call_count, 2)

    def test_timeout_returns_structured_error(self):
        session = MagicMock()
        session.post.side_effect = requests.Timeout("timed out")
        with patch.object(t.time, "sleep"):
            out = t.call_api("qr_code", {"text": "hi"}, "qr-code", timeout=5, max_retries=1, backoff_seconds=0.01, session=session)
        self.assertEqual(out["error"], "timeout")
        self.assertEqual(session.post.call_count, 2)

    def test_non_json_and_invalid_timeout(self):
        session = MagicMock()
        session.post.return_value = self._mock_response(500, json_raises=True)
        out = t.call_api("qr_code", {"text": "hi"}, "qr-code", max_retries=0, session=session)
        self.assertEqual(out["error"], "http_500")

        bad = t.call_api("qr_code", {"text": "hi"}, "qr-code", timeout=0, session=session)
        self.assertEqual(bad["error"], "invalid_timeout")


if __name__ == "__main__":
    unittest.main()
