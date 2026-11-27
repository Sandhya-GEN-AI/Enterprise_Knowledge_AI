
import unittest
import tempfile
from pathlib import Path

from app.preprocessing import (
    normalize_unicode,
    normalize_whitespace,
    remove_unwanted_characters,
    clean_text
)

from app.document_loader import load_text_file


class TestPreprocessing(unittest.TestCase):

    def test_unicode_normalization(self):

        result = normalize_unicode("Cafe\u0301")

        self.assertEqual(result, "Café")

    def test_multiple_spaces(self):

        result = normalize_whitespace(
            "Employees     receive    benefits"
        )

        self.assertEqual(
            result,
            "Employees receive benefits"
        )

    def test_tab_normalization(self):

        result = normalize_whitespace(
            "Annual\t\tleave\tpolicy"
        )

        self.assertEqual(
            result,
            "Annual leave policy"
        )

    def test_line_endings(self):

        result = normalize_whitespace(
            "Annual leave\r\nSick leave\rRemote work"
        )

        self.assertEqual(
            result,
            "Annual leave\nSick leave\nRemote work"
        )

    def test_paragraph_preservation(self):

        result = normalize_whitespace(
            "First paragraph\n\n\n\nSecond paragraph"
        )

        self.assertEqual(
            result,
            "First paragraph\n\nSecond paragraph"
        )

    def test_control_character_removal(self):

        result = remove_unwanted_characters(
            "Employee\x00 benefits\x07"
        )

        self.assertEqual(
            result,
            "Employee benefits"
        )

    def test_bom_removal(self):

        result = remove_unwanted_characters(
            "\ufeffEmployee Handbook"
        )

        self.assertEqual(
            result,
            "Employee Handbook"
        )

    def test_vertical_whitespace(self):

        result = remove_unwanted_characters(
            "Annual leave\vSick leave\fRemote work"
        )

        self.assertEqual(
            result,
            "Annual leave\nSick leave\nRemote work"
        )

    def test_currency_and_numbers(self):

        result = clean_text(
            "  Reimbursement:   ₹15,000 per year.  "
        )

        self.assertEqual(
            result,
            "Reimbursement: ₹15,000 per year."
        )

    def test_multilingual_text(self):

        text = "తెలుగు हिंदी English"

        self.assertEqual(
            clean_text(text),
            text
        )

    def test_empty_text(self):

        self.assertEqual(
            clean_text(""),
            ""
        )

    def test_whitespace_only(self):

        self.assertEqual(
            clean_text("  \t\n  "),
            ""
        )

    def test_invalid_input(self):

        with self.assertRaises(TypeError):

            clean_text(123)

    def test_idempotency(self):

        text = (
            "  Employee\x00   benefits"
            "\n\n\nTraining    policy.  "
        )

        cleaned_once = clean_text(text)
        cleaned_twice = clean_text(cleaned_once)

        self.assertEqual(
            cleaned_once,
            cleaned_twice
        )

    def test_document_loader_integration(self):

        with tempfile.TemporaryDirectory() as folder:

            path = Path(folder) / "noisy_policy.txt"

            raw_text = (
                "\ufeffEmployee\x00    benefits"
                "\tpolicy."
            )

            path.write_text(
                raw_text,
                encoding="utf-8"
            )

            documents = load_text_file(path)

            self.assertEqual(len(documents), 1)

            self.assertEqual(
                documents[0]["text"],
                "Employee benefits policy."
            )

            self.assertEqual(
                documents[0]["source"],
                "noisy_policy.txt"
            )

            self.assertIsNone(
                documents[0]["page"]
            )

            self.assertEqual(
                documents[0]["file_type"],
                "txt"
            )

            self.assertEqual(
                path.read_text(encoding="utf-8"),
                raw_text
            )


if __name__ == "__main__":
    unittest.main()
