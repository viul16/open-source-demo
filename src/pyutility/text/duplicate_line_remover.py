def remove_duplicate_lines(text):
    """
    Remove duplicate lines while preserving their original order.

    Args:
        text (str): The input text.

    Returns:
        str: Text containing only unique lines.

    Raises:
        TypeError: If the input is not a string.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    lines = text.splitlines()

    unique_lines = []
    seen = set()

    for line in lines:
        if line not in seen:
            unique_lines.append(line)
            seen.add(line)

    return "\n".join(unique_lines)