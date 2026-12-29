import unicodedata


_APOSTROPHES = {"'", "\u2019"}
_HYPHENS = {"-", "\u2010", "\u2011"}


def _is_word_character(char):
    """Check whether a character belongs to a word."""
    category = unicodedata.category(char)

    return category[0] in {"L", "N", "M"} or category == "Pc"


def _tokenize(text):
    """Extract Unicode-aware words while preserving internal connectors."""
    words = []
    current_word = []

    for index, char in enumerate(text):
        if _is_word_character(char):
            current_word.append(char)

        elif (
            char in _APOSTROPHES | _HYPHENS
            and current_word
            and index + 1 < len(text)
            and _is_word_character(text[index + 1])
        ):
            current_word.append(char)

        else:
            if current_word:
                words.append("".join(current_word))
                current_word = []

    if current_word:
        words.append("".join(current_word))

    return words


def count_word_frequency(text):
    """Count the frequency of each word in the given text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if not text:
        return {}

    normalized_text = unicodedata.normalize("NFC", text)

    words = _tokenize(normalized_text)

    frequency = {}

    for word in words:
        word = unicodedata.normalize("NFC", word.casefold())
        frequency[word] = frequency.get(word, 0) + 1

    return frequency