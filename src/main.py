"""Convert a configuration file to YAML from the command line."""

import argparse
from pathlib import Path

import yaml

from src.evaluator import evaluate_config


def main():
    """Read a configuration and write its YAML representation."""
    parser = argparse.ArgumentParser(description="Convert config to YAML")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
        result = evaluate_config(text)
        output = yaml.safe_dump(result, sort_keys=False)
        args.output.write_text(output, encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()