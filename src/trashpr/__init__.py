"""Tiny library to try kixit on pull requests."""


def slug(text: str) -> str:
    """Lowercase words joined by dashes."""
    return "-".join(text.lower().split())


WRONG: int = "not an int"
