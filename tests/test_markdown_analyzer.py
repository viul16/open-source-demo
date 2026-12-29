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

    def test_all_heading_levels(self):
        text = (
            "# Heading 1\n"
            "## Heading 2\n"
            "### Heading 3\n"
            "#### Heading 4\n"
            "##### Heading 5\n"
            "###### Heading 6"
        )

        result = analyze_markdown(text)

        self.assertEqual(
            result["headings"],
            [
                "Heading 1",
                "Heading 2",
                "Heading 3",
                "Heading 4",
                "Heading 5",
                "Heading 6",
            ]
        )

    def test_multiple_links_and_images(self):
        text = (
            "[Google](https://google.com)\n"
            "[GitHub](https://github.com)\n"
            "![Logo](logo.png)\n"
            "![Banner](banner.png)"
        )

        result = analyze_markdown(text)

        self.assertEqual(
            result["links"],
            [
                ("Google", "https://google.com"),
                ("GitHub", "https://github.com"),
            ]
        )

        self.assertEqual(
            result["images"],
            [
                ("Logo", "logo.png"),
                ("Banner", "banner.png"),
            ]
        )

    def test_multiple_code_blocks(self):
        text = (
            "```python\n"
            "print('Hello')\n"
            "```\n"
            "\n"
            "```javascript\n"
            "console.log('Hello');\n"
            "```"
        )

        result = analyze_markdown(text)

        self.assertEqual(
            result["code_blocks"],
            [
                "```python\nprint('Hello')\n```",
                "```javascript\nconsole.log('Hello');\n```",
            ]
        )

    def test_images_are_not_counted_as_links(self):
        text = (
            "[Google](https://google.com)\n"
            "![Logo](logo.png)"
        )

        result = analyze_markdown(text)

        self.assertEqual(
            result["links"],
            [("Google", "https://google.com")]
        )

        self.assertEqual(
            result["images"],
            [("Logo", "logo.png")]
        )

    def test_unicode_word_count(self):
        text = "# Café\nनमस्ते दुनिया"

        result = analyze_markdown(text)

        self.assertEqual(result["word_count"], 3)

    def test_unicode_and_numeric_word_count(self):
        text = "Café naïve Python3 word_count 123"

        result = analyze_markdown(text)

        self.assertEqual(result["word_count"], 5)

    def test_ignore_headings_inside_code_blocks(self):
        text = (
            "# Actual Heading\n"
            "```python\n"
            "# Not a Markdown heading\n"
            "print('Hello')\n"
            "```"
        )

        result = analyze_markdown(text)

        self.assertEqual(
            result["headings"],
            ["Actual Heading"]
        )

if __name__ == "__main__":
    unittest.main()
