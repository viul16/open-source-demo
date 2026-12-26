
import unittest

from pyutility.text.word_frequency import count_word_frequency


class TestCountWordFrequency(unittest.TestCase):

    def test_count_words(self):
        text = "Python is easy. Python is powerful!"
        expected = {
            "python": 2,
            "is": 2,
            "easy": 1,
            "powerful": 1
        }
        self.assertEqual(count_word_frequency(text), expected)

    def test_case_insensitive_count(self):
        text = "Python python PYTHON"
        expected = {"python": 3}
        self.assertEqual(count_word_frequency(text), expected)

    def test_ignore_punctuation(self):
        text = "Hello, world! Hello."
        expected = {"hello": 2, "world": 1}
        self.assertEqual(count_word_frequency(text), expected)

    def test_repeated_words(self):
        text = "apple apple apple banana"
        expected = {"apple": 3, "banana": 1}
        self.assertEqual(count_word_frequency(text), expected)

    def test_empty_text(self):
        self.assertEqual(count_word_frequency(""), {})

    def test_whitespace_only(self):
        self.assertEqual(count_word_frequency("   \n\t  "), {})

    def test_single_word(self):
        self.assertEqual(count_word_frequency("Python"), {"python": 1})

    def test_numbers(self):
        self.assertEqual(count_word_frequency("Python 123 Python 456"), {
            "python": 2,
            "123": 1,
            "456": 1
        })

    def test_contractions(self):
        self.assertEqual(
            count_word_frequency("don't don't it's"),
            {"don't": 2, "it's": 1}
        )

    def test_hyphenated_words(self):
        self.assertEqual(
            count_word_frequency("real-world real-time"),
            {"real-world": 1, "real-time": 1}
        )

    def test_underscores(self):
        self.assertEqual(
            count_word_frequency("word_count word_count"),
            {"word_count": 2}
        )

    def test_unicode_words(self):
        self.assertEqual(
            count_word_frequency("café naïve café"),
            {"café": 2, "naïve": 1}
        )

    def test_hindi_words(self):
        self.assertEqual(
            count_word_frequency("नमस्ते नमस्ते"),
            {"नमस्ते": 2}
        )

    def test_alphanumeric_words(self):
        self.assertEqual(
            count_word_frequency("Python3 Python3"),
            {"python3": 2}
        )

    def test_none_input(self):
        with self.assertRaises(TypeError):
            count_word_frequency(None)

    def test_integer_input(self):
        with self.assertRaises(TypeError):
            count_word_frequency(123)

    def test_curly_apostrophe(self):
        self.assertEqual(
            count_word_frequency("don’t don’t"),
            {"don’t": 2}
        )

    def test_arabic_combining_marks(self):
        self.assertEqual(
            count_word_frequency("مُحَمَّد مُحَمَّد"),
            {"مُحَمَّد": 2}
        )

    def test_unicode_hyphen(self):
        self.assertEqual(
            count_word_frequency("real‑world real‑world"),
            {"real‑world": 2}
        )

    def test_unicode_normalization(self):
        self.assertEqual(
            count_word_frequency("café cafe\u0301"),
            {"café": 2}
        )

    def test_unicode_casefolding(self):
        self.assertEqual(
            count_word_frequency("Straße STRASSE"),
            {"strasse": 2}
        )

    def test_leading_connector(self):
        self.assertEqual(
            count_word_frequency("'hello -world"),
            {"hello": 1, "world": 1}
        )

    def test_trailing_connector(self):
        self.assertEqual(
            count_word_frequency("hello- world'"),
            {"hello": 1, "world": 1}
        )

    def test_repeated_connectors(self):
        self.assertEqual(
            count_word_frequency("hello--world"),
            {"hello": 1, "world": 1}
        )

    def test_multiple_internal_connectors(self):
        self.assertEqual(
            count_word_frequency("don't-stop"),
            {"don't-stop": 1}
        )

if __name__ == "__main__":
    unittest.main()
