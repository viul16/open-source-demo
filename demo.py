
from pyutility.text import (
    analyze_text,
    count_word_frequency,
    remove_duplicate_lines,
    analyze_markdown,
    compare_text,
)

from pyutility.data import validate_json, format_json


# Sample text
text = """
Python is a powerful programming language.
Developers write clean and efficient code.
Artificial Intelligence is transforming the world rapidly.
Python developers build applications, websites, and AI systems.
Good developers practice coding every day.
Coding consistently improves problem-solving skills.
In 2026, AI tools are becoming increasingly popular.
Machine Learning, Deep Learning, and Generative AI are exciting fields!
Is Python easy to learn? YES, it is!
Python is simple, flexible, and powerful.
"""


# 1. Text Analyzer
print("\n===== TEXT ANALYZER =====")

analysis = analyze_text(text)

for key, value in analysis.items():
    print(f"{key}: {value}")


# 2. Word Frequency Counter
print("\n===== WORD FREQUENCY COUNTER =====")

frequency = count_word_frequency(text)

for word, count in frequency.items():
    print(f"{word}: {count}")


# 3. Duplicate Line Remover
print("\n===== DUPLICATE LINE REMOVER =====")

duplicate_text = """Python
Java
Python
C++
Java"""

cleaned_text = remove_duplicate_lines(duplicate_text)

print("Original text:")
print(duplicate_text)

print("\nAfter removing duplicates:")
print(cleaned_text)


# 4. Markdown Analyzer
print("\n===== MARKDOWN ANALYZER =====")

markdown_text = """
# PyUtility

A useful Python toolkit.

## Features

- Text Analyzer
- JSON Validator

[GitHub](https://github.com)
"""

markdown_result = analyze_markdown(markdown_text)

for key, value in markdown_result.items():
    print(f"{key}: {value}")


# 5. Text Difference Checker
print("\n===== TEXT DIFFERENCE CHECKER =====")

old_text = """Python is easy.
Java is popular.
C++ is powerful."""

new_text = """Python is easy.
Java is widely used.
C++ is powerful.
JavaScript is popular."""

difference = compare_text(old_text, new_text)

for key, value in difference.items():
    print(f"{key}: {value}")


# 6. JSON Validator
print("\n===== JSON VALIDATOR =====")

json_data = '{"name": "PyUtility", "version": "0.1.0", "language": "Python"}'

print("Valid JSON:", validate_json(json_data))

print("\nFormatted JSON:")
print(format_json(json_data))
