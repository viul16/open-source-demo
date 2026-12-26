# PyUtility

**A collection of practical Python utilities that make everyday developer tasks easier.**

PyUtility is an open-source Python library that brings together useful, reusable utilities for common text-processing, data-validation, and developer tasks.

It is designed with a modular architecture, simple interfaces, and automated tests.

## Features

### Text & Document Utilities

| Utility | Description | Status |
|---|---|---|
| Text Analyzer | Analyze words, characters, lines, and sentences in text or files, with chunk-based file processing | Implemented |
| Word Frequency Counter | Count word occurrences with Unicode-aware tokenization, case folding, and support for contractions and hyphenated words | Implemented |
| Text Difference Checker | Compare two pieces of text | Implemented |
| Duplicate Line Remover | Remove repeated lines from text | Implemented |
| Markdown Analyzer | Analyze Markdown content | Implemented |
| Text Case Converter | Convert text between different cases | Planned |

### Data Utilities

| Utility | Description | Status |
|---|---|---|
| JSON Validator | Validate, format, and minify JSON | Implemented |
| JSON Error Details | Retrieve JSON parsing error details | Implemented |
| JSON to Python | Convert JSON into Python data | Implemented |
| Python to JSON | Convert Python data into JSON | Implemented |
| JSON File Operations | Validate, format, and minify JSON files | Implemented |
| JSON Comparison | Compare two JSON documents | Implemented |
| CSV Analyzer | Analyze CSV files | Planned |
| XML Validator | Validate XML documents | Planned |
| YAML Validator | Validate YAML documents | Planned |

More utilities will be added as the project develops.

## Requirements

- Python 3.12 or newer
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/viul16/open-source-demo.git
cd open-source-demo
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install PyUtility in editable mode:

```bash
python -m pip install -e .
```

## Usage

Import the utilities directly from the package.

### Text Analyzer

```python
from pyutility.text import analyze_text, analyze_file

# Analyze text directly.
text_result = analyze_text("Python is easy to learn.")
print(text_result)

# Analyze a UTF-8 file without loading the entire file into memory.
file_result = analyze_file("examples/sample.txt")
print(file_result)
```

**Note:** Sentence counting uses punctuation-based heuristics and recognizes common abbreviations and decimal numbers. It is not full natural language processing (NLP).

### Word Frequency Counter

Count the frequency of words in text using Unicode-aware tokenization and case-insensitive matching.

**Features:**
- Counts repeated words and numeric tokens.
- Handles accented characters and Unicode combining marks.
- Supports contractions and hyphenated words.
- Preserves underscores in identifiers.
- Uses Unicode normalization and case folding.
- Raises `TypeError` for non-string inputs.
- Requires no additional dependencies.

**Basic Usage:**

```python
from pyutility.text import count_word_frequency

text = "Python is easy. Python is powerful."

result = count_word_frequency(text)

print(result)
```

Output:

```python
{
    "python": 2,
    "is": 2,
    "easy": 1,
    "powerful": 1
}
```

**Unicode Example:**

```python
result = count_word_frequency("café CAFÉ नमस्ते नमस्ते")

print(result)
```

Output:

```python
{
    "café": 2,
    "नमस्ते": 2
}
```

**Limitations:** The tokenizer recognizes Unicode characters but does not perform language-specific word segmentation for languages such as Japanese, Chinese, and Thai. These languages require dedicated tokenization approaches.
```

### Text Difference Checker

```python
from pyutility.text import compare_text

result = compare_text(
    "Hello Python",
    "Hello World"
)

print(result)
```

### Duplicate Line Remover

```python
from pyutility.text import remove_duplicate_lines

result = remove_duplicate_lines(
    "Python\nJava\nPython\nC++"
)

print(result)
```

### Markdown Analyzer

```python
from pyutility.text import analyze_markdown

result = analyze_markdown(
    "# PyUtility\n\nA useful Python project."
)

print(result)
```

### JSON Validator

```python
from pyutility.data import validate_json, format_json

json_text = '{"name": "PyUtility", "version": "0.1.0"}'

print(validate_json(json_text))

formatted = format_json(json_text)
print(formatted)
```

## Project Structure

```text
open-source-demo/
├── examples/
│   ├── sample.json
│   └── sample.txt
├── src/
│   └── pyutility/
│       ├── __init__.py
│       ├── text/
│       │   ├── __init__.py
│       │   ├── text_analyzer.py
│       │   ├── word_frequency.py
│       │   ├── text_diff.py
│       │   ├── duplicate_line_remover.py
│       │   └── markdown_analyzer.py
│       └── data/
│           ├── __init__.py
│           └── json_validator.py
├── tests/
│   ├── __init__.py
│   ├── test_duplicate_line_remover.py
│   ├── test_text_diff.py
│   ├── test_text_analyzer.py
│   ├── test_markdown_analyzer.py
│   ├── test_json_validator.py
│   └── test_word_frequency.py
├── demo.py
├── pyproject.toml
└── README.md
```

## Running the Demo

From the project directory:

```bash
python demo.py
```

The demo showcases the implemented utilities.

## Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

## Development

PyUtility follows these development principles:

- Simple and readable code
- Modular package architecture
- Reusable functions
- Automated testing
- Clear documentation
- Reliable and maintainable implementations

## Future Plans

Planned improvements include:

- Additional text and document utilities
- CSV, XML, and YAML tools
- File and folder management utilities
- Developer productivity tools
- Encoding and conversion utilities
- Improved documentation and examples

## Contributing

Contributions, suggestions, bug reports, and improvements are welcome.

1. Fork the repository.
2. Create a new branch for your changes.
3. Make your changes and add tests.
4. Run the test suite.
5. Submit a pull request.

For significant changes, open an issue first to discuss your proposal.

## License

This project is licensed under the MIT License.
