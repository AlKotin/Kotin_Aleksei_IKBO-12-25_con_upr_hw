"""Check the grammar and syntax error reporting."""

import unittest

from src.parser import parse_config


class ParserTests(unittest.TestCase):
    """Check syntax of every type of value and declaration."""

    def test_hex_numbers(self):
        """Recognize both prefixes and mixed-case hexadecimal digits."""
        self.assertEqual(parse_config("0x2a"), [42])
        self.assertEqual(parse_config("0XfF"), [255])

    def test_nested_mapping_and_constant(self):
        """Recognize a declaration and a reference in a nested map."""
        text = "var Limit = 0xA begin inner := begin n := ^(Limit); end; end"
        expected = [
            ("Limit", 10),
            ("mapping", [("inner", ("mapping", [
                ("n", ("reference", "Limit")),
            ]))]),
        ]
        self.assertEqual(parse_config(text), expected)

    def test_empty_mapping_and_names(self):
        """Accept empty maps and names that contain keyword text."""
        text = "begin end := begin end; beginner := 0x1; end"
        expected = [("mapping", [
            ("end", ("mapping", [])),
            ("beginner", 1),
        ])]
        self.assertEqual(parse_config(text), expected)

    def test_syntax_errors(self):
        """Reject malformed values, names, and extra input."""
        invalid = (
            "", "42", "0xG", "0xA 0xB", "varx = 0x1 0x2",
            "begin keyone := 0x1 end", "begin key1 := 0x1; end",
            "begin key := 0x1;", "var x 0x1 ^(x)", "^(x",
        )
        for text in invalid:
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "line .*column"):
                    parse_config(text)