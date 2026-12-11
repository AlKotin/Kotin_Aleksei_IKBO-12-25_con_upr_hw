"""Check evaluation of configuration values and constants."""

import unittest

from src.evaluator import evaluate_config


class EvaluatorTests(unittest.TestCase):
    """Check scalars, nested dictionaries, and semantic errors."""

    def test_scalar_and_empty_mapping(self):
        """Evaluate a number and an empty dictionary."""
        self.assertEqual(evaluate_config("0xA"), 10)
        self.assertEqual(evaluate_config("begin end"), {})

    def test_dictionary_constant(self):
        """Resolve nested maps, scalar references, and aliases."""
        text = (
            "var Count = 0xA\n"
            "var Default = begin count := ^(Count); end\n"
            "var Alias = ^(Default)\n"
            "begin primary := ^(Default); secondary := ^(Alias); end"
        )
        expected = {"primary": {"count": 10}, "secondary": {"count": 10}}
        self.assertEqual(evaluate_config(text), expected)

    def test_root_reference(self):
        """Allow a reference as the root value."""
        self.assertEqual(evaluate_config("var Size = 0Xff ^(Size)"), 255)

    def test_semantic_errors(self):
        """Reject unknown constants and repeated declarations or keys."""
        cases = (
            ("^(Missing)", "Unknown constant"),
            ("var a = ^(b) var b = 0x1 ^(a)", "Unknown constant"),
            ("var a = 0x1 var a = 0x2 ^(a)", "Duplicate constant"),
            ("begin a := 0x1; a := 0x2; end", "Duplicate dictionary key"),
        )
        for text, message in cases:
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, message):
                    evaluate_config(text)