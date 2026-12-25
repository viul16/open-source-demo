import re
from pathlib import Path

_CHUNK_SIZE = 64 * 1024
_ABBREVIATIONS = (
    "mr", "mrs", "ms", "dr", "prof",
    "sr", "jr", "st", "vs", "etc"
)
class _IncrementalWordCounter:
    """Count words and characters across text chunks."""

    def __init__(self):
        self.words = 0
        self.in_word = False
        self.characters = 0
        self.characters_without_spaces = 0

    def update(self, chunk):
        for character in chunk:
            self.characters += 1

            if not character.isspace():
                self.characters_without_spaces += 1
                if not self.in_word:
                    self.words += 1
                    self.in_word = True
            else:
                self.in_word = False


class _IncrementalLineCounter:
    """Count lines across text chunks using splitlines() semantics."""

    _SEPARATORS = {
        "\n", "\r", "\v", "\f",
        "\x1c", "\x1d", "\x1e",
        "\x85", "\u2028", "\u2029"
    }

    def __init__(self):
        self.lines = 0
        self.has_content = False
        self.previous_was_cr = False

    def update(self, chunk):
        for character in chunk:
            if character in self._SEPARATORS:
                if character == "\n" and self.previous_was_cr:
                    self.previous_was_cr = False
                    continue

                self.lines += 1
                self.has_content = False
                self.previous_was_cr = character == "\r"
            else:
                self.has_content = True
                self.previous_was_cr = False

    def finish(self):
        return self.lines + int(self.has_content)



class _IncrementalSentenceCounter:
    """Count sentence-ending punctuation across text chunks."""


    def __init__(self):
        self.sentences = 0
        self.in_punctuation = False
        self.pending_period = False
        self.history = ""

    def _process(self, character):
        if character in ".!?":
            if not self.in_punctuation:
                self.sentences += 1
            self.in_punctuation = True
        else:
            self.in_punctuation = False

    def _resolve_period(self, next_character=None):
        previous_character = self.history[-1:]

        is_decimal = (
            next_character is not None
            and previous_character
            and previous_character.isdecimal()
            and next_character.isdecimal()
        )

        is_abbreviation = self.history.lower().endswith(
            _ABBREVIATIONS
        )

        if not is_decimal and not is_abbreviation:
            self._process(".")

        self.history = (self.history + ".")[-4:]
        self.pending_period = False

    def update(self, chunk):
        for character in chunk:
            if self.pending_period:
                self._resolve_period(character)

            if character == ".":
                self.pending_period = True
            else:
                self._process(character)
                self.history = (self.history + character)[-4:]

    def finish(self):
        if self.pending_period:
            self._resolve_period()

        return self.sentences



class _TextStatistics:
    """Collect text statistics incrementally across chunks."""

    def __init__(self):
        self.word_counter = _IncrementalWordCounter()
        self.line_counter = _IncrementalLineCounter()
        self.sentence_counter = _IncrementalSentenceCounter()

    def update(self, chunk):
        self.word_counter.update(chunk)
        self.line_counter.update(chunk)
        self.sentence_counter.update(chunk)

    def finish(self):
        return {
            "words": self.word_counter.words,
            "characters": self.word_counter.characters,
            "characters_without_spaces": (
                self.word_counter.characters_without_spaces
            ),
            "lines": self.line_counter.finish(),
            "sentences": self.sentence_counter.finish(),
        }


def _count_sentences(text):
    """Count sentence-ending punctuation using simple heuristics."""

    if not text.strip():
        return 0




    protected = text

    # Protect decimal points between digits.
    protected = re.sub(
        r"(?<=\d)\.(?=\d)",
        "",
        protected
    )

    # Protect common abbreviations.
    for abbreviation in _ABBREVIATIONS:
        protected = re.sub(
            re.escape(abbreviation + "."),
            abbreviation,
            protected,
            flags=re.IGNORECASE
        )

    # Count groups of sentence-ending punctuation once.
    endings = re.findall(r"[.!?]+", protected)

    return len(endings)

def analyze_text(text):
    """
    Analyze text and return basic text statistics.

    Args:
        text (str): The input text to analyze.

    Returns:
        dict: Word, character, line, and sentence statistics.

    Note:
        Sentence counting uses punctuation-based heuristics and recognizes
        common abbreviations and decimal numbers. It is not full NLP.

    Raises:
        TypeError: If the input is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    statistics = _TextStatistics()
    statistics.update(text)

    return statistics.finish()


def analyze_file(file_path):
    """
    Read a text file and return its statistics.

    Args:
        file_path (str or Path): Path to the text file.

    Returns:
        dict: Contains word, character, line, and sentence counts.

    Note:
        Sentence counting uses punctuation-based heuristics and recognizes
        common abbreviations and decimal numbers. It is not full NLP.

    Raises:
        TypeError: If file_path is not a string or Path object.
        ValueError: If the file path is empty or whitespace-only.
        FileNotFoundError: If the specified file does not exist.
        IsADirectoryError: If the path points to a directory.
        PermissionError: If the file cannot be accessed.
        UnicodeDecodeError: If the file contains invalid UTF-8 data.
    """

    if not isinstance(file_path, (str, Path)):
        raise TypeError("File path must be a string or Path object.")

    if not str(file_path).strip():
        raise ValueError("File path cannot be empty.")

    statistics = _TextStatistics()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            while True:
                chunk = file.read(_CHUNK_SIZE)

                if not chunk:
                    break

                statistics.update(chunk)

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

    return statistics.finish()
