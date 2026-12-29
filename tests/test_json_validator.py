
import unittest
import json
import tempfile
from pathlib import Path

from pyutility.data.json_validator import (
    compare_json,
    format_json_file,
    json_to_python,
    minify_json,
    minify_json_file,
    python_to_json,
    validate_json,
    get_json_error_details,
    format_json,
    validate_json_file
)


class TestValidateJson(unittest.TestCase):

    def test_valid_json(self):
        result = validate_json('{"name": "Vipul", "age": 20}')
        self.assertTrue(result["valid"])

    def test_invalid_json(self):
        result = validate_json('{"name": "Vipul",}')
        self.assertFalse(result["valid"])

    def test_empty_json(self):
        result = validate_json("")
        self.assertFalse(result["valid"])

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            validate_json(123)

    def test_json_array(self):
        result = validate_json('[1, 2, 3]')
        self.assertTrue(result["valid"])

    def test_json_boolean(self):
        result = validate_json('true')
        self.assertTrue(result["valid"])

    def test_json_null(self):
        result = validate_json('null')
        self.assertTrue(result["valid"])

    def test_invalid_json_error_details(self):
        result = get_json_error_details('{"name": "Vipul",}')

        self.assertIsNotNone(result["error"])
        self.assertEqual(result["line"], 1)
        self.assertEqual(result["column"], 17)

    def test_whitespace_only_json(self):
        result = validate_json("   ")

        self.assertFalse(result["valid"])
        self.assertIsNone(result["line"])
        self.assertIsNone(result["column"])

    def test_valid_json_error_details(self):
        result = get_json_error_details('{"name": "Vipul"}')

        self.assertIsNone(result["error"])
        self.assertIsNone(result["line"])
        self.assertIsNone(result["column"])

    def test_non_string_error_details(self):
        with self.assertRaises(TypeError):
            get_json_error_details(123)

    def test_format_json(self):
        result = format_json('{"name":"Vipul","age":20}')

        expected = '{\n    "name": "Vipul",\n    "age": 20\n}'
        self.assertEqual(result, expected)

    def test_format_nested_json(self):
        result = format_json('{"student":{"name":"Vipul"}}')

        self.assertIn('"student": {', result)
        self.assertIn('    "name": "Vipul"', result)

    def test_format_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            format_json('{"name": "Vipul",}')

    def test_minify_json(self):
        result = minify_json(
            '{\n    "name": "Vipul",\n    "age": 20\n}'
        )

        expected = '{"name":"Vipul","age":20}'
        self.assertEqual(result, expected)

    def test_minify_nested_json(self):
        result = minify_json('{"student": {"name": "Vipul"}}')

        self.assertEqual(result, '{"student":{"name":"Vipul"}}')

    def test_minify_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            minify_json('{"name": "Vipul",}')

    def test_validate_valid_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "valid.json"
            file_path.write_text(
                '{"name": "Vipul"}',
                encoding="utf-8"
            )

            result = validate_json_file(file_path)

            self.assertTrue(result["valid"])

    def test_validate_invalid_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "invalid.json"
            file_path.write_text(
                '{"name": "Vipul",}',
                encoding="utf-8"
            )

            result = validate_json_file(file_path)

            self.assertFalse(result["valid"])
            self.assertEqual(result["line"], 1)

    def test_validate_missing_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missing.json"

            with self.assertRaises(FileNotFoundError):
                validate_json_file(file_path)

    def test_validate_json_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaises(IsADirectoryError):
                validate_json_file(temp_dir)

    def test_json_to_python(self):
        json_text = '{"name": "Vipul", "age": 20}'

        result = json_to_python(json_text)

        self.assertEqual(
            result,
            {"name": "Vipul", "age": 20}
        )

    def test_json_to_python_nested(self):
        json_text = (
            '{"student": {"name": "Vipul"}, "marks": [80, 90]}'
        )

        result = json_to_python(json_text)

        self.assertEqual(
            result,
            {"student": {"name": "Vipul"}, "marks": [80, 90]}
        )

    def test_json_to_python_invalid(self):
        json_text = '{"name": "Vipul",}'

        with self.assertRaises(json.JSONDecodeError):
            json_to_python(json_text)

    def test_python_to_json(self):
        python_data = {"name": "Vipul", "age": 20}

        result = python_to_json(python_data)

        self.assertEqual(
            json.loads(result),
            python_data
        )

    def test_python_to_json_nested(self):
        python_data = {
            "student": {"name": "Vipul"},
            "marks": [80, 90]
        }

        result = python_to_json(python_data)

        self.assertEqual(
            json.loads(result),
            python_data
        )

    def test_python_to_json_unsupported_type(self):
        python_data = {1, 2, 3}

        with self.assertRaises(TypeError):
            python_to_json(python_data)

    def test_format_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.json"
            output_path = Path(temp_dir) / "formatted.json"

            input_path.write_text(
                '{"name":"Vipul","age":20}',
                encoding="utf-8"
            )

            result = format_json_file(input_path, output_path)

            self.assertTrue(output_path.exists())
            self.assertEqual(result, str(output_path))
            self.assertEqual(
                json.loads(output_path.read_text(encoding="utf-8")),
                {"name": "Vipul", "age": 20}
            )

    def test_format_json_file_preserves_original(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.json"
            output_path = Path(temp_dir) / "formatted.json"

            original_content = '{"name":"Vipul","age":20}'
            input_path.write_text(
                original_content,
                encoding="utf-8"
            )

            format_json_file(input_path, output_path)

            self.assertEqual(
                input_path.read_text(encoding="utf-8"),
                original_content
            )

    def test_format_invalid_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "invalid.json"
            output_path = Path(temp_dir) / "formatted.json"

            input_path.write_text(
                '{"name":"Vipul",}',
                encoding="utf-8"
            )

            with self.assertRaises(json.JSONDecodeError):
                format_json_file(input_path, output_path)

    def test_minify_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.json"
            output_path = Path(temp_dir) / "minified.json"

            input_path.write_text(
                '{\n    "name": "Vipul",\n    "age": 20\n}',
                encoding="utf-8"
            )

            result = minify_json_file(input_path, output_path)

            self.assertTrue(output_path.exists())
            self.assertEqual(result, str(output_path))
            self.assertEqual(
                output_path.read_text(encoding="utf-8"),
                '{"name":"Vipul","age":20}'
            )

    def test_minify_json_file_preserves_original(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.json"
            output_path = Path(temp_dir) / "minified.json"

            original_content = (
                '{\n    "name": "Vipul",\n    "age": 20\n}'
            )

            input_path.write_text(
                original_content,
                encoding="utf-8"
            )

            minify_json_file(input_path, output_path)

            self.assertEqual(
                input_path.read_text(encoding="utf-8"),
                original_content
            )

    def test_minify_invalid_json_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "invalid.json"
            output_path = Path(temp_dir) / "minified.json"

            input_path.write_text(
                '{"name":"Vipul",}',
                encoding="utf-8"
            )

            with self.assertRaises(json.JSONDecodeError):
                minify_json_file(input_path, output_path)

    # JSON Comparison Tests

    def test_compare_json(self):
        json1 = '{"name": "Vipul", "age": 20, "city": "Nagpur"}'
        json2 = '{"name": "Vipul", "age": 21, "country": "India"}'

        result = compare_json(json1, json2)

        self.assertEqual(result["added"], {"country": "India"})
        self.assertEqual(result["removed"], {"city": "Nagpur"})
        self.assertEqual(
            result["modified"],
            {"age": {"old": 20, "new": 21}}
        )
        self.assertEqual(result["unchanged"], {"name": "Vipul"})

    def test_compare_identical_json(self):
        json1 = '{"name": "Vipul", "age": 20}'

        result = compare_json(json1, json1)

        self.assertEqual(result["added"], {})
        self.assertEqual(result["removed"], {})
        self.assertEqual(result["modified"], {})
        self.assertEqual(
            result["unchanged"],
            {"name": "Vipul", "age": 20}
        )

    def test_compare_invalid_json(self):
        json1 = '{"name": "Vipul",}'
        json2 = '{"name": "Vipul"}'

        with self.assertRaises(json.JSONDecodeError):
            compare_json(json1, json2)

    def test_compare_non_object_json(self):
        json1 = '[1, 2, 3]'
        json2 = '{"name": "Vipul"}'

        with self.assertRaises(ValueError):
            compare_json(json1, json2)

    def test_compare_nested_json(self):
        json1 = '{"student": {"name": "Vipul", "age": 20}}'
        json2 = '{"student": {"name": "Vipul", "age": 21}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {"student.age": {"old": 20, "new": 21}}
        )
        self.assertEqual(
            result["unchanged"],
            {"student.name": "Vipul"}
        )

    def test_compare_nested_added_removed(self):
        json1 = '{"student": {"name": "Vipul", "age": 20}}'
        json2 = '{"student": {"name": "Vipul", "city": "Nagpur"}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {"student.city": "Nagpur"}
        )
        self.assertEqual(
            result["removed"],
            {"student.age": 20}
        )

    def test_compare_json_lists(self):
        json1 = '{"marks": [80, 90, 70]}'
        json2 = '{"marks": [80, 95, 70]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {"marks[1]": {"old": 90, "new": 95}}
        )

    def test_compare_json_list_length(self):
        json1 = '{"marks": [80, 90]}'
        json2 = '{"marks": [80, 90, 100]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {"marks[2]": 100}
        )

    def test_compare_empty_nested_objects(self):
        json1 = '{"student": {}}'
        json2 = '{"student": {}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["unchanged"],
            {"student": {}}
        )

    def test_compare_empty_nested_lists(self):
        json1 = '{"marks": []}'
        json2 = '{"marks": []}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["unchanged"],
            {"marks": []}
        )

    def test_compare_nested_object_added(self):
        json1 = '{"name": "Vipul"}'
        json2 = (
            '{"name": "Vipul", "address": '
            '{"city": "Nagpur", "country": "India"}}'
        )

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {
                "address": {
                    "city": "Nagpur",
                    "country": "India"
                }
            }
        )

        self.assertEqual(
            result["unchanged"],
            {"name": "Vipul"}
        )

    def test_compare_nested_object_removed(self):
        json1 = (
            '{"name": "Vipul", "address": '
            '{"city": "Nagpur", "country": "India"}}'
        )
        json2 = '{"name": "Vipul"}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["removed"],
            {
                "address": {
                    "city": "Nagpur",
                    "country": "India"
                }
            }
        )

        self.assertEqual(
            result["unchanged"],
            {"name": "Vipul"}
        )

    def test_compare_different_data_types(self):
        json1 = '{"age": 20}'
        json2 = '{"age": "20"}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "age": {
                    "old": 20,
                    "new": "20"
                }
            }
        )

    def test_compare_boolean_and_integer(self):
        json1 = '{"active": true}'
        json2 = '{"active": 1}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "active": {
                    "old": True,
                    "new": 1
                }
            }
        )

    def test_compare_null_and_missing_key(self):
        json1 = '{"name": null}'
        json2 = '{}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["removed"],
            {"name": None}
        )

    def test_compare_different_types_in_list(self):
        json1 = '{"values": [true, 10]}'
        json2 = '{"values": [1, "10"]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "values[0]": {
                    "old": True,
                    "new": 1
                },
                "values[1]": {
                    "old": 10,
                    "new": "10"
                }
            }
        )

    def test_compare_nested_lists(self):
        json1 = '{"matrix": [[1, 2], [3, 4]]}'
        json2 = '{"matrix": [[1, 5], [3, 4]]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "matrix[0][1]": {
                    "old": 2,
                    "new": 5
                }
            }
        )

    def test_compare_objects_inside_list(self):
        json1 = '{"users": [{"name": "Amit", "age": 20}]}'
        json2 = '{"users": [{"name": "Amit", "age": 21}]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "users[0].age": {
                    "old": 20,
                    "new": 21
                }
            }
        )

    def test_compare_object_added_inside_list(self):
        json1 = '{"users": []}'
        json2 = '{"users": [{"name": "Amit", "age": 20}]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {
                "users[0]": {
                    "name": "Amit",
                    "age": 20
                }
            }
        )

    def test_compare_object_removed_inside_list(self):
        json1 = '{"users": [{"name": "Amit", "age": 20}]}'
        json2 = '{"users": []}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["removed"],
            {
                "users[0]": {
                    "name": "Amit",
                    "age": 20
                }
            }
        )

    def test_compare_empty_object_inside_list(self):
        json1 = '{"users": [{}]}'
        json2 = '{"users": [{}]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["unchanged"],
            {"users[0]": {}}
        )

    def test_compare_empty_list_inside_object(self):
        json1 = '{"profile": {"skills": []}}'
        json2 = '{"profile": {"skills": []}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["unchanged"],
            {"profile.skills": []}
        )

    def test_compare_null_to_value(self):
        json1 = '{"name": null}'
        json2 = '{"name": "Amit"}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {"name": {"old": None, "new": "Amit"}}
        )

    def test_compare_integer_and_float(self):
        json1 = '{"price": 10}'
        json2 = '{"price": 10.0}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {"price": {"old": 10, "new": 10.0}}
        )

    def test_compare_list_and_object(self):
        json1 = '{"data": [1, 2]}'
        json2 = '{"data": {"first": 1, "second": 2}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "data": {
                    "old": [1, 2],
                    "new": {"first": 1, "second": 2}
                }
            }
        )

    def test_compare_list_order_changed(self):
        json1 = '{"colors": ["red", "blue"]}'
        json2 = '{"colors": ["blue", "red"]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "colors[0]": {"old": "red", "new": "blue"},
                "colors[1]": {"old": "blue", "new": "red"}
            }
        )

    def test_compare_nested_list_element_added(self):
        json1 = '{"values": [1]}'
        json2 = '{"values": [1, 2]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {"values[1]": 2}
        )

    def test_compare_nested_list_element_removed(self):
        json1 = '{"values": [1, 2]}'
        json2 = '{"values": [1]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["removed"],
            {"values[1]": 2}
        )

    def test_compare_deeply_nested_value(self):
        json1 = (
            '{"company": {"teams": [{"members": '
            '[{"name": "Amit"}]}]}}'
        )
        json2 = (
            '{"company": {"teams": [{"members": '
            '[{"name": "Rahul"}]}]}}'
        )

        result = compare_json(json1, json2)

        self.assertEqual(
            result["modified"],
            {
                "company.teams[0].members[0].name": {
                    "old": "Amit",
                    "new": "Rahul"
                }
            }
        )

    def test_compare_empty_object_to_populated_object(self):
        json1 = '{"profile": {}}'
        json2 = '{"profile": {"name": "Amit"}}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {"profile.name": "Amit"}
        )

    def test_compare_empty_list_to_populated_list(self):
        json1 = '{"values": []}'
        json2 = '{"values": [10, 20]}'

        result = compare_json(json1, json2)

        self.assertEqual(
            result["added"],
            {
                "values[0]": 10,
                "values[1]": 20
            }
        )

    # Additional edge-case tests

    def test_compare_non_string_input(self):
        with self.assertRaises(TypeError):
            compare_json(123, '{"name": "Vipul"}')

    def test_compare_invalid_second_json(self):
        json1 = '{"name": "Vipul"}'
        json2 = '{"name": }'

        with self.assertRaises(json.JSONDecodeError):
            compare_json(json1, json2)

    def test_compare_non_object_second_json(self):
        json1 = '{"name": "Vipul"}'
        json2 = '[1, 2, 3]'

        with self.assertRaises(ValueError):
            compare_json(json1, json2)

    def test_compare_empty_root_objects(self):
        json1 = '{}'
        json2 = '{}'

        result = compare_json(json1, json2)

        self.assertEqual(result["added"], {})
        self.assertEqual(result["removed"], {})
        self.assertEqual(result["modified"], {})
        self.assertEqual(result["unchanged"], {})


if __name__ == "__main__":
    unittest.main()
