"""Evaluate constant declarations and nested configuration values."""

from copy import deepcopy

from src.parser import parse_config


def _resolve(value, constants):
    """Evaluate one value, including nested dictionary entries."""
    if isinstance(value, int):
        return value

    kind, payload = value
    if kind == "reference":
        if payload not in constants:
            raise ValueError(f"Unknown constant: {payload}")
        return deepcopy(constants[payload])

    result = {}
    for name, item in payload:
        if name in result:
            raise ValueError(f"Duplicate dictionary key: {name}")
        result[name] = _resolve(item, constants)
    return result


def evaluate_config(text):
    """Evaluate constant declarations and return the root value."""
    *declarations, root = parse_config(text)
    constants = {}
    for name, value in declarations:
        if name in constants:
            raise ValueError(f"Duplicate constant: {name}")
        constants[name] = _resolve(value, constants)
    return _resolve(root, constants)