"""Check YAML file generation through the command line."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

SUCCESS = 0
ARGUMENT_ERROR = 2


def run_sample(directory, text):
    """Write a sample input and run the converter."""
    source = Path(directory) / "sample.cfg"
    output = Path(directory) / "result.yaml"
    source.write_text(text, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-m", "src.main",
         "--input", str(source), "--output", str(output)],
        capture_output=True,
        text=True,
        check=False,
    )
    return result, output


class CliTests(unittest.TestCase):
    """Check an actual file and the syntax error diagnostic."""

    def test_writes_yaml(self):
        """Write the evaluated dictionary to the requested path."""
        text = "var Limit = 0xA begin count := ^(Limit); end"
        with tempfile.TemporaryDirectory() as directory:
            result, output = run_sample(directory, text)
            self.assertEqual(result.returncode, SUCCESS, result.stderr)
            self.assertEqual(yaml.safe_load(output.read_text()), {"count": 10})

    def test_invalid_input(self):
        """Report the location and leave the output absent."""
        text = "begin\n  count := 0x4\nend\n"
        with tempfile.TemporaryDirectory() as directory:
            result, output = run_sample(directory, text)
            self.assertEqual(result.returncode, ARGUMENT_ERROR)
            self.assertIn("line 3, column 1", result.stderr)
            self.assertFalse(output.exists())