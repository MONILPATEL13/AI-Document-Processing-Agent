"""Tests that run without Ollama.  Usage: python -m unittest discover tests"""
import json
import unittest

from src.extract import extract_text
from src.llm import extract_fields, validate

GOOD = {
    "vendor": "Sunrise Stationers (Sample)", "invoice_number": "SS-1001",
    "date": "2026-10-05",
    "line_items": [{"description": "A4 paper ream", "quantity": 5,
                    "unit_price": 280, "amount": 1400}],
    "tax_amount": 252, "total_amount": 1652,
}


class BasicTests(unittest.TestCase):
    def test_reads_sample_pdf(self):
        self.assertIn("SS-1001", extract_text("sample_data/invoice_001.pdf"))

    def test_correct_data_passes(self):
        self.assertEqual(validate(GOOD), [])

    def test_wrong_total_is_found(self):
        self.assertTrue(validate({**GOOD, "total_amount": 9999}))

    def test_agent_retries_after_a_wrong_answer(self):
        replies = iter([json.dumps({**GOOD, "total_amount": 9999}), json.dumps(GOOD)])
        result = extract_fields("Invoice Date: 2026-10-05",
                                ask=lambda messages, model: next(replies))
        self.assertEqual(result["attempts"], 2)
        self.assertEqual(result["problems"], [])

    def test_indian_date_is_read_day_first(self):
        reply = json.dumps({**GOOD, "date": "05/10/2026"})
        result = extract_fields("Invoice Date: 05/10/2026",
                                ask=lambda messages, model: reply)
        self.assertEqual(result["data"]["date"], "2026-10-05")

    def test_reformatted_date_needs_review(self):
        reply = json.dumps({**GOOD, "date": "2026-05-10"})
        result = extract_fields("Invoice Date: 05/10/2026",
                                ask=lambda messages, model: reply)
        self.assertTrue(result["problems"])


if __name__ == "__main__":
    unittest.main()
