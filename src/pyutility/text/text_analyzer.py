from pathlib import Path
def analyze_text(text):
    """
    Analyze text and return basic text statistics.

    Args:
        text (str): The input text to analyze.

    Returns:
        dict: Word count, character count, line count,
              and sentence count.

    Raises:
        TypeError: If the input is not a string.
    """

    # Validate input
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    words = text.split()
    lines = text.splitlines()

    sentences = (
        text.count(".")
        + text.count("!")
        + text.count("?")
    )

    result = {
        "words": len(words),
        "characters": len(text),
        "characters_without_spaces": len(
            "".join(text.split())
        ),
        "lines": len(lines),
        "sentences": sentences
    }

    return result


def analyze_file(file_path):
    """
    Read a text file and return its statistics.

    Args:
        file_path (str or Path): Path to the text file.

    Returns:
        dict: Contains word, character, line, and sentence counts.

    Raises:
        TypeError: If file_path is not a string or Path object.
        FileNotFoundError: If the specified file does not exist.
        IsADirectoryError: If the path points to a directory.
        PermissionError: If the file cannot be accessed.
        UnicodeDecodeError: If the file contains invalid UTF-8 data.
    """

    if not isinstance(file_path, (str, Path)):
        raise TypeError("File path must be a string or Path object.")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"File not found: {file_path}"
        ) from error

    except IsADirectoryError as error:
        raise IsADirectoryError(
            f"Expected a file, but received a directory: {file_path}"
        ) from error

    except PermissionError as error:
        raise PermissionError(
            f"Permission denied while accessing file: {file_path}"
        ) from error

    except UnicodeDecodeError as error:
        raise UnicodeDecodeError(
            error.encoding,
            error.object,
            error.start,
            error.end,
            f"Unable to decode file as UTF-8: {file_path}"
        ) from error

    return analyze_text(text)
