import difflib


def compare_text(text1, text2):
    """
    Compare two text inputs and identify added,
    removed, and unchanged lines.

    Args:
        text1 (str): Original text.
        text2 (str): New text.

    Returns:
        dict: Added, removed, and unchanged lines.

    Raises:
        TypeError: If either input is not a string.
    """

    if not isinstance(text1, str) or not isinstance(text2, str):
        raise TypeError("Both inputs must be strings.")

    lines1 = text1.splitlines()
    lines2 = text2.splitlines()

    matcher = difflib.SequenceMatcher(None, lines1, lines2)

    result = {
        "added": [],
        "removed": [],
        "unchanged": []
    }

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag == "equal":
            result["unchanged"].extend(lines1[i1:i2])

        elif tag == "delete":
            result["removed"].extend(lines1[i1:i2])

        elif tag == "insert":
            result["added"].extend(lines2[j1:j2])

        elif tag == "replace":
            result["removed"].extend(lines1[i1:i2])
            result["added"].extend(lines2[j1:j2])

    return result
