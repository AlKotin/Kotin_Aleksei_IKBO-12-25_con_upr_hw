"""Inspect the parsed configuration from the command line."""

import argparse
from pathlib import Path

from src.parser import parse_config


def main():
    """Read a text file and print the parsed representation."""
    parser = argparse.ArgumentParser(description="Parse configuration")
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()

    try:
        text = args.input.read_text(encoding="utf-8")
        print(parse_config(text))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()