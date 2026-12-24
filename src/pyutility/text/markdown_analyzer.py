import re


def analyze_markdown(text):
    """
    Analyze Markdown text and extract basic document statistics.

    Args:
        text (str): Markdown content.

    Returns:
        dict: Headings, links, images, code blocks, and word count.

    Raises:
        TypeError: If the input is not a string.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    headings = re.findall(r"^#{1,6}\s+(.+)$", text, re.MULTILINE)

    links = re.findall(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", text)

    images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", text)

    code_blocks = re.findall(r"```.*?```", text, re.DOTALL)

    words = re.findall(r"\b\w+\b", text)

    return {
        "headings": headings,
        "links": links,
        "images": images,
        "code_blocks": code_blocks,
        "word_count": len(words),
    }