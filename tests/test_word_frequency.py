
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


if __name__ == "__main__":
    unittest.main()
