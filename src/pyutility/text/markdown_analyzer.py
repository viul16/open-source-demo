import re
import unicodedata


def _count_words(text):
    """Count words while supporting Unicode combining marks."""
    count = 0
    in_word = False

    for char in text:
        category = unicodedata.category(char)

        if category[0] in {"L", "N"} or category == "Pc":
            if not in_word:
                count += 1
            in_word = True
        elif category[0] == "M" and in_word:
            continue
        else:
            in_word = False

    return count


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

    markdown_without_code = re.sub(
        r"```.*?```", "", text, flags=re.DOTALL
    )

    headings = re.findall(
        r"^#{1,6}\s+(.+)$",
        markdown_without_code,
        re.MULTILINE
    )

    links = re.findall(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", text)
    images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", text)
    code_blocks = re.findall(r"```.*?```", text, re.DOTALL)
    word_count = _count_words(text)

    return {
        "headings": headings,
        "links": links,
        "images": images,
        "code_blocks": code_blocks,
        "word_count": word_count,
    }
