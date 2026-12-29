import unittest

from pyutility.text.text_diff import compare_text


class TestCompareText(unittest.TestCase):

    def test_compare_normal_text(self):
        result = compare_text(
            "Python is easy.\nI love coding.",
            "Python is powerful.\nI love coding."
        )

        self.assertEqual(result["removed"], ["Python is easy."])
        self.assertEqual(result["added"], ["Python is powerful."])
        self.assertEqual(result["unchanged"], ["I love coding."])

    def test_added_lines(self):
        result = compare_text(
            "Python is easy.",
            "Python is easy.\nPython is powerful."
        )

        self.assertEqual(result["added"], ["Python is powerful."])

    def test_removed_lines(self):
        result = compare_text(
            "Python is easy.\nI love coding.",
            "Python is easy."
        )

        self.assertEqual(result["removed"], ["I love coding."])

    def test_modified_lines(self):
        result = compare_text(
            "Hello World",
            "Hello Python"
        )

        self.assertEqual(result["removed"], ["Hello World"])
        self.assertEqual(result["added"], ["Hello Python"])

    def test_identical_text(self):
        result = compare_text(
            "Python is easy.",
            "Python is easy."
        )

        self.assertEqual(result["added"], [])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["unchanged"], ["Python is easy."])

    def test_empty_inputs(self):
        result = compare_text("", "")

        self.assertEqual(result["added"], [])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["unchanged"], [])

    def test_added_to_empty_text(self):
        result = compare_text(
            "",
            "Python is easy."
        )

        self.assertEqual(result["added"], ["Python is easy."])
        self.assertEqual(result["removed"], [])

    def test_removed_to_empty_text(self):
        result = compare_text(
            "Python is easy.",
            ""
        )

        self.assertEqual(result["removed"], ["Python is easy."])
        self.assertEqual(result["added"], [])

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            compare_text(None, "Python")

        with self.assertRaises(TypeError):
            compare_text("Python", 123)

    def test_multiple_changes(self):
        result = compare_text(
            "Line 1\nLine 2\nLine 3",
            "Line 1\nNew Line 2\nLine 4"
        )

        self.assertEqual(
            result["removed"],
            ["Line 2", "Line 3"]
        )

        self.assertEqual(
            result["added"],
            ["New Line 2", "Line 4"]
        )

        self.assertEqual(
            result["unchanged"],
            ["Line 1"]
        )

    def test_blank_lines(self):
        result = compare_text(
            "Line 1\n\nLine 3",
            "Line 1\nLine 2\n\nLine 3"
        )

        self.assertEqual(result["added"], ["Line 2"])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["unchanged"], ["Line 1", "", "Line 3"])

    def test_repeated_lines(self):
        result = compare_text(
            "Python\nPython\nJava",
            "Python\nJava"
        )

        self.assertEqual(result["removed"], ["Python"])
        self.assertEqual(result["added"], [])
        self.assertEqual(result["unchanged"], ["Python", "Java"])

    def test_different_line_endings(self):
        result = compare_text(
            "Python\r\nJava\r\n",
            "Python\nJava\n"
        )

        self.assertEqual(result["added"], [])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["unchanged"], ["Python", "Java"])

    def test_trailing_newline(self):
        result = compare_text("Hello", "Hello\n")

        self.assertEqual(result["added"], [])
        self.assertEqual(result["removed"], [])
        self.assertEqual(result["unchanged"], ["Hello"])

if __name__ == "__main__":
    unittest.main()
