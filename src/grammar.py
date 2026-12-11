"""Define the grammar of the variant 9 configuration language."""

import pyparsing as pp


def _number(tokens):
    """Convert a hexadecimal token to an integer."""
    return int(tokens[0], 16)


def _pair(tokens):
    """Keep a name and its value together."""
    return [tuple(tokens)]


def _reference(tokens):
    """Mark a reference to a constant."""
    return [("reference", tokens[0])]


def _mapping(tokens):
    """Keep dictionary entries in source order."""
    return [("mapping", list(tokens))]


def build_grammar():
    """Build the recursive grammar for a complete configuration."""
    name = pp.Regex(r"[a-zA-Z]+").setName("name")
    number = pp.Regex(r"0[xX][0-9a-fA-F]+").setName("hex number")
    number.setParseAction(_number)

    value = pp.Forward()
    ref = pp.Suppress("^") - pp.Suppress("(") - name - pp.Suppress(")")
    ref.setParseAction(_reference)

    entry = (name + pp.Suppress(":=")) - value - pp.Suppress(";")
    entry.setParseAction(_pair)
    begin = pp.Keyword("begin").suppress()
    end = pp.Keyword("end").suppress()
    mapping = begin - pp.ZeroOrMore(entry) - end
    mapping.setParseAction(_mapping)
    value <<= number | mapping | ref

    var = pp.Keyword("var").suppress()
    declaration = var - name - pp.Suppress("=") - value
    declaration.setParseAction(_pair)
    return pp.ZeroOrMore(declaration) + value