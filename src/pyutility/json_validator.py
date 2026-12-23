
import json
from pathlib import Path


def validate_json(json_text):
    """
    Validate a JSON string.

    Args:
        json_text (str): JSON data to validate.

    Returns:
        dict: Validation status and error details.

    Raises:
        TypeError: If input is not a string.
    """

    if not isinstance(json_text, str):
        raise TypeError("JSON input must be a string.")

    if not json_text.strip():
        return {
            "valid": False,
            "error": "JSON input is empty.",
            "line": None,
            "column": None
        }

    details = get_json_error_details(json_text)

    if details["error"] is None:
        return {
            "valid": True,
            "error": None,
            "line": None,
            "column": None
        }

    return {
        "valid": False,
        "error": details["error"],
        "line": details["line"],
        "column": details["column"]
    }


def get_json_error_details(json_text):
    """
    Get JSON parsing error details.

    Args:
        json_text (str): JSON data.

    Returns:
        dict: Error message, line and column.
    """

    if not isinstance(json_text, str):
        raise TypeError("JSON input must be a string.")

    try:
        json.loads(json_text)

        return {
            "error": None,
            "line": None,
            "column": None
        }

    except json.JSONDecodeError as error:
        return {
            "error": error.msg,
            "line": error.lineno,
            "column": error.colno
        }


def format_json(json_text):
    """
    Format JSON with proper indentation.

    Args:
        json_text (str): JSON data.

    Returns:
        str: Formatted JSON string.
    """

    data = json.loads(json_text)

    return json.dumps(data, indent=4)


def minify_json(json_text):
    """
    Remove unnecessary whitespace from JSON.

    Args:
        json_text (str): JSON data.

    Returns:
        str: Minified JSON string.
    """

    data = json.loads(json_text)

    return json.dumps(data, separators=(",", ":"))


def validate_json_file(file_path):
    """
    Validate JSON from a file.

    Args:
        file_path (str or Path): JSON file path.

    Returns:
        dict: Validation result.
    """

    if not isinstance(file_path, (str, Path)):
        raise TypeError("File path must be a string or Path object.")

    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        json_text = file.read()

    return validate_json(json_text)


def json_to_python(json_text):
    """
    Convert JSON string into Python data.

    Args:
        json_text (str): JSON data.

    Returns:
        Python object: Converted data.

    Raises:
        TypeError: If input is not a string.
    """

    if not isinstance(json_text, str):
        raise TypeError("JSON input must be a string.")

    return json.loads(json_text)


def python_to_json(python_data):
    """
    Convert Python data into JSON string.

    Args:
        python_data: Python data.

    Returns:
        str: JSON string.
    """

    return json.dumps(python_data)


def format_json_file(input_path, output_path):
    """
    Format a JSON file and save the result.

    Args:
        input_path: Original JSON file path.
        output_path: Formatted JSON file path.

    Returns:
        str: Output file path.
    """

    with open(input_path, "r", encoding="utf-8") as file:
        json_text = file.read()

    formatted_json = format_json(json_text)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(formatted_json)

    return str(output_path)


def minify_json_file(input_path, output_path):
    """
    Minify a JSON file and save the result.

    Args:
        input_path: Original JSON file path.
        output_path: Minified JSON file path.

    Returns:
        str: Output file path.
    """

    with open(input_path, "r", encoding="utf-8") as file:
        json_text = file.read()

    minified_json = minify_json(json_text)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(minified_json)

    return str(output_path)


def compare_json(json1, json2):
    """
    Compare two JSON documents, including nested objects and lists.

    Args:
        json1 (str): First JSON document.
        json2 (str): Second JSON document.

    Returns:
        dict: Added, removed, modified, and unchanged values.

    Raises:
        TypeError: If either input is not a string.
        json.JSONDecodeError: If either JSON document is invalid.
        ValueError: If either JSON document is not an object.
    """

    if not isinstance(json1, str) or not isinstance(json2, str):
        raise TypeError("Both JSON inputs must be strings.")

    data1 = json.loads(json1)
    data2 = json.loads(json2)

    if not isinstance(data1, dict) or not isinstance(data2, dict):
        raise ValueError("Both JSON documents must contain objects.")

    result = {
        "added": {},
        "removed": {},
        "modified": {},
        "unchanged": {}
    }

    def compare_values(value1, value2, path):

        if isinstance(value1, dict) and isinstance(value2, dict):

            # Handle empty dictionaries
            if not value1 and not value2:
                if path:
                    result["unchanged"][path] = value1
                return

            # Compare dictionary keys
            for key in value2:
                new_path = f"{path}.{key}" if path else key

                if key not in value1:
                    result["added"][new_path] = value2[key]

                else:
                    compare_values(
                        value1[key],
                        value2[key],
                        new_path
                    )

            # Find removed keys
            for key in value1:
                if key not in value2:
                    new_path = f"{path}.{key}" if path else key
                    result["removed"][new_path] = value1[key]

        elif isinstance(value1, list) and isinstance(value2, list):

            # Handle empty lists
            if not value1 and not value2:
                result["unchanged"][path] = value1
                return

            common_length = min(len(value1), len(value2))

            # Compare common list elements
            for index in range(common_length):
                new_path = f"{path}[{index}]"

                compare_values(
                    value1[index],
                    value2[index],
                    new_path
                )

            # Find added list elements
            for index in range(common_length, len(value2)):
                new_path = f"{path}[{index}]"
                result["added"][new_path] = value2[index]

            # Find removed list elements
            for index in range(common_length, len(value1)):
                new_path = f"{path}[{index}]"
                result["removed"][new_path] = value1[index]

        # Check for modified values
        elif type(value1) is not type(value2) or value1 != value2:
            result["modified"][path] = {
                "old": value1,
                "new": value2
            }

        # Check for unchanged values
        else:
            result["unchanged"][path] = value1

    compare_values(data1, data2, "")

    return result
