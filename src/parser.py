"""Parse configuration text and report syntax error locations."""

from pyparsing import ParseBaseException

from src.grammar import build_grammar

GRAMMAR = build_grammar()


def parse_config(text):
    """Return constant declarations followed by the root value."""
    try:
        return GRAMMAR.parseString(text, parseAll=True).asList()
    except ParseBaseException as error:
        message = (
            f"Syntax error at line {error.lineno}, column {error.col}: "
            f"{error.msg}"
        )
        raise ValueError(message) from error