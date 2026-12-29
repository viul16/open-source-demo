import unittest

from pyutility.text.duplicate_line_remover import remove_duplicate_lines


class TestRemoveDuplicateLines(unittest.TestCase):

    def test_remove_duplicate_lines(self):
        text = "Python\nJava\nPython\nC++\nJava"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "Python\nJava\nC++")

    def test_no_duplicate_lines(self):
        text = "Python\nJava\nC++"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, text)

    def test_empty_string(self):
        self.assertEqual(remove_duplicate_lines(""), "")

    def test_single_line(self):
        self.assertEqual(remove_duplicate_lines("Python"), "Python")

    def test_whitespace_only_lines(self):
        text = "Python\n\nJava\n\nPython"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "Python\n\nJava")

    def test_preserve_line_order(self):
        text = "C++\nPython\nJava\nC++"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "C++\nPython\nJava")

    def test_case_sensitive(self):
        text = "Python\npython\nPython"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "Python\npython")

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            remove_duplicate_lines(123)

    def test_whitespace_differences(self):
        text = "Python\n Python\nPython"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "Python\n Python")

    def test_different_line_endings(self):
        text = "Python\r\nJava\r\nPython"

        result = remove_duplicate_lines(text)

        self.assertEqual(result, "Python\nJava")

if __name__ == "__main__":
    unittest.main()
