
import re


def count_word_frequency(text):
    """Count the frequency of each word in the given text."""

    if not text:
        return {}

    words = re.findall(r"\b\w+\b", text.lower())

    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency
