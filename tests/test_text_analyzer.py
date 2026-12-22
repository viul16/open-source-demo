import unittest
import tempfile
from unittest import mock
from pathlib import Path

from src.pyutility.text_analyzer import analyze_text, analyze_file


class TestAnalyzeText(unittest.TestCase):

    def test_analyze_normal_text(self):
        result = analyze_text("Python is easy")

        self.assertEqual(result["words"], 3)
        self.assertEqual(result["characters"], 14)
        self.assertEqual(result["characters_without_spaces"], 12)

    def test_analyze_empty_text(self):
        result = analyze_text("")

        self.assertEqual(result["words"], 0)
        self.assertEqual(result["characters"], 0)
        self.assertEqual(result["characters_without_spaces"], 0)
        self.assertEqual(result["lines"], 0)
        self.assertEqual(result["sentences"], 0)

    def test_analyze_multiple_lines(self):
        result = analyze_text("Python\nis\nawesome")

        self.assertEqual(result["words"], 3)
        self.assertEqual(result["characters"], 17)
        self.assertEqual(result["characters_without_spaces"], 15)
        self.assertEqual(result["lines"], 3)
        self.assertEqual(result["sentences"], 0)

    def test_analyze_whitespace_only(self):
        result = analyze_text("     ")

        self.assertEqual(result["words"], 0)
        self.assertEqual(result["characters"], 5)
        self.assertEqual(result["characters_without_spaces"], 0)
        self.assertEqual(result["lines"], 1)
        self.assertEqual(result["sentences"], 0)

    def test_analyze_sentences(self):
        result = analyze_text(
            "Python is easy. I love coding! Is Python useful?"
        )

        self.assertEqual(result["sentences"], 3)

    def test_analyze_mixed_punctuation(self):
        result = analyze_text("Hello! How are you? I am learning Python.")

        self.assertEqual(result["words"], 8)
        self.assertEqual(result["characters"], 41)
        self.assertEqual(result["characters_without_spaces"], 34)
        self.assertEqual(result["lines"], 1)
        self.assertEqual(result["sentences"], 3)

    def test_analyze_invalid_input(self):
        with self.assertRaises(TypeError):
            analyze_text(None)

        with self.assertRaises(TypeError):
            analyze_text(123)

    def test_analyze_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"

            file_path.write_text(
                "Python is easy.",
                encoding="utf-8"
            )

            result = analyze_file(file_path)

            self.assertEqual(result["words"], 3)
            self.assertEqual(result["characters"], 15)
            self.assertEqual(result["characters_without_spaces"], 13)
            self.assertEqual(result["sentences"], 1)

    def test_analyze_file_not_found(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_file = Path(temp_dir) / "missing.txt"

            with self.assertRaisesRegex(
                FileNotFoundError, "File not found"
            ):
                analyze_file(missing_file)

    def test_analyze_file_invalid_path(self):
        with self.assertRaisesRegex(
            TypeError, "File path must be a string or Path object"
        ):
            analyze_file(123)

    def test_analyze_file_is_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaisesRegex(
                IsADirectoryError, "Expected a file"
            ):
                analyze_file(temp_dir)

    def test_analyze_file_permission_error(self):
        with unittest.mock.patch(
            "builtins.open",
            side_effect=PermissionError("Access denied")
        ):
            with self.assertRaisesRegex(
                PermissionError, "Permission denied"
            ):
                analyze_file("restricted.txt")

    def test_analyze_file_permission_error(self):
        with mock.patch(
            "builtins.open",
            side_effect=PermissionError("Access denied")
        ):
            with self.assertRaisesRegex(
                PermissionError, "Permission denied"
            ):
                analyze_file("restricted.txt")

    def test_analyze_file_invalid_encoding(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "invalid.txt"

            file_path.write_bytes(b"\xff\xfe\xfa")

            with self.assertRaisesRegex(
                UnicodeDecodeError, "Unable to decode file as UTF-8"
            ):
                analyze_file(file_path)
