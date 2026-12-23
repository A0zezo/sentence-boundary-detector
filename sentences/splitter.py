"""Split text into sentences with rules for the cases a plain ". " split gets wrong.

A period ends a sentence unless it belongs to a known abbreviation ("Dr."), an initial ("J."), a
decimal number ("3.14") or an ellipsis, and a boundary is only accepted when what follows looks like
the start of a new sentence: a capital letter, a digit, a quote, or the end of the text. These are
rules, not a model, and the docstring is honest about that.
"""
from __future__ import annotations

import re

ABBREVIATIONS = {
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "etc", "fig", "no", "vol",
    "e.g", "i.e", "cf", "al", "approx", "dept", "est", "inc", "ltd", "co", "jan", "feb",
    "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct", "nov", "dec",
}

_BOUNDARY = re.compile(r"([.!?]+)([\"')\]]*)(\s+)")


def _previous_token(text: str, position: int) -> str:
    start = position
    while start > 0 and not text[start - 1].isspace():
        start -= 1
    return text[start:position]


def _is_abbreviation(token: str) -> bool:
    cleaned = token.strip("\"'([{").lower()
    if not cleaned:
        return False
    if cleaned in ABBREVIATIONS:
        return True
    return len(cleaned) == 1 and cleaned.isalpha()          # an initial such as "J."


def _is_decimal(text: str, position: int) -> bool:
    if text[position] != ".":
        return False
    before = text[position - 1] if position > 0 else ""
    after = text[position + 1] if position + 1 < len(text) else ""
    return before.isdigit() and after.isdigit()


def split(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not text.strip():
        return []
    sentences = []
    start = 0
    for match in _BOUNDARY.finditer(text):
        punctuation = match.group(1)
        position = match.start(1)
        following = text[match.end():]
        if not following.strip():
            continue
        if set(punctuation) == {"."}:
            if _is_decimal(text, position):
                continue
            if _is_abbreviation(_previous_token(text, position)):
                continue
            # an ellipsis is a boundary only when what follows starts a new sentence, which the
            # lowercase check below already decides
        next_character = following.lstrip()[0]
        if next_character.islower():
            continue
        end = match.end(2)
        sentence = text[start:end].strip()
        if sentence:
            sentences.append(sentence)
        start = match.end()
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences
