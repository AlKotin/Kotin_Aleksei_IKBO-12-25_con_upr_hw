"""Inspect the evaluated configuration from the command line."""

import argparse
from pathlib import Path

from src.evaluator import evaluate_config


def main():
    """Read a text file and print the evaluated value."""
    parser = argparse.ArgumentParser(description="Evaluate configuration")
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
        print(evaluate_config(text))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()