import unittest

from pyutility.text.markdown_analyzer import analyze_markdown


class TestAnalyzeMarkdown(unittest.TestCase):

    def test_extract_headings(self):
        text = "# Heading 1\n## Heading 2"

        result = analyze_markdown(text)

        self.assertEqual(result["headings"], ["Heading 1", "Heading 2"])

    def test_extract_links(self):
        text = "[Google](https://google.com)"

        result = analyze_markdown(text)

        self.assertEqual(
            result["links"],
            [("Google", "https://google.com")]
        )

    def test_extract_images(self):
        text = "![Logo](logo.png)"

        result = analyze_markdown(text)

        self.assertEqual(
            result["images"],
            [("Logo", "logo.png")]
        )

    def test_extract_code_blocks(self):
        text = "```python\nprint('Hello')\n```"

        result = analyze_markdown(text)

        self.assertEqual(result["code_blocks"], [text])

    def test_word_count(self):
        text = "# Python\nPython is easy to learn."

        result = analyze_markdown(text)

        self.assertEqual(result["word_count"], 6)

    def test_empty_string(self):
        result = analyze_markdown("")

        self.assertEqual(result["headings"], [])
        self.assertEqual(result["links"], [])
        self.assertEqual(result["images"], [])
        self.assertEqual(result["code_blocks"], [])
        self.assertEqual(result["word_count"], 0)

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            analyze_markdown(123)


if __name__ == "__main__":
    unittest.main()