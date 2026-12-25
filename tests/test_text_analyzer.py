import unittest
import tempfile
from unittest import mock
from pathlib import Path

from pyutility.text.text_analyzer import (
    analyze_text,
    analyze_file,
    _IncrementalSentenceCounter,
    _count_sentences,
)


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

    def test_analyze_tabs_and_mixed_whitespace(self):
        result = analyze_text("Python\tis\nawesome")

        self.assertEqual(result["words"], 3)
        self.assertEqual(result["characters"], 17)
        self.assertEqual(result["characters_without_spaces"], 15)
        self.assertEqual(result["lines"], 2)

    def test_analyze_windows_line_endings(self):
        result = analyze_text("Python is easy.\r\nI love coding.")

        self.assertEqual(result["words"], 6)
        self.assertEqual(result["lines"], 2)
        self.assertEqual(result["sentences"], 2)

    def test_analyze_trailing_newline(self):
        result = analyze_text("Python is easy.\n")

        self.assertEqual(result["words"], 3)
        self.assertEqual(result["lines"], 1)

    def test_analyze_unicode_text(self):
        result = analyze_text("Café 😊 is great!")

        self.assertEqual(result["words"], 4)
        self.assertEqual(result["characters"], 16)
        self.assertEqual(result["characters_without_spaces"], 13)
        self.assertEqual(result["sentences"], 1)

    def test_analyze_empty_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "empty.txt"
            file_path.write_text("", encoding="utf-8")

            result = analyze_file(file_path)

            self.assertEqual(result, analyze_text(""))

    def test_analyze_repeated_sentence_punctuation(self):
        result = analyze_text("Hello!!!")
        self.assertEqual(result["sentences"], 1)

    def test_analyze_decimal_number(self):
        result = analyze_text("Version 3.14 is available.")
        self.assertEqual(result["sentences"], 1)

    def test_analyze_ellipsis(self):
        result = analyze_text("Wait... really?")
        self.assertEqual(result["sentences"], 2)

    def test_analyze_common_abbreviation(self):
        result = analyze_text("Dr. Smith is here.")
        self.assertEqual(result["sentences"], 1)

    def test_analyze_file_empty_path(self):
        with self.assertRaisesRegex(
            ValueError, "File path cannot be empty."
        ):
            analyze_file("")

    def test_analyze_file_whitespace_path(self):
        with self.assertRaisesRegex(
            ValueError, "File path cannot be empty."
        ):
            analyze_file("   ")

    def test_analyze_file_matches_analyze_text(self):
        text = (
            "Dr. Smith uses Python 3.14.\n"
            "It is powerful!!! Wait... really?"
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "comparison.txt"
            file_path.write_text(text, encoding="utf-8")

            self.assertEqual(
                analyze_file(file_path),
                analyze_text(text)
            )

    def test_analyze_file_reads_in_chunks(self):
        text = "Python is powerful. " * 20

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "large.txt"
            mocked_file = mock.mock_open(read_data=text)

            with mock.patch(
                "pyutility.text.text_analyzer._CHUNK_SIZE", 10
            ), mock.patch("builtins.open", mocked_file):
                result = analyze_file(file_path)

            read_calls = mocked_file.return_value.read.call_args_list

            self.assertEqual(result, analyze_text(text))
            self.assertGreater(len(read_calls), 1)
            self.assertTrue(
                all(call.args == (10,) for call in read_calls)
            )


class TestIncrementalSentenceCounter(unittest.TestCase):

    def test_matches_sentence_counter_across_chunk_sizes(self):
        samples = [
            "Mrs. Smith met Mr. Jones.",
            "Dr. Rao and Prof. Sharma are here!",
            "The value is 123.456. Correct?",
            "etc. Next item follows.",
            "MR. SMITH is here.",
            "Hello... Dr. Rao! Really?",
            "Version 3.14.15 is available.",
            "Unicode: नमस्ते। Python!",
            "Mr.\\nSmith is here.",
            "A...B!!! C???",
        ]

        for text in samples:
            expected = _count_sentences(text)

            for size in (1, 2, 3, 5, 8):
                counter = _IncrementalSentenceCounter()

                for index in range(0, len(text), size):
                    counter.update(text[index:index + size])

                self.assertEqual(
                    counter.finish(),
                    expected,
                    msg=f"Failed for {text!r}, chunk size {size}",
                )
