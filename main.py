#!/usr/bin/env python3
"""Grandpa's funniest one-liner, as a text he would really send.

The comedy is in the format as much as the joke: a grandpa announcing
himself in capitals at the start of his own text, reporting a small
grocery-store incident with total confidence, recruiting the family
chat as his press office, and then signing off as if the first line
had not already told you exactly who this was.

Standard library only, no network. Writes one line, at most 200
characters, to /output/entry.txt.
"""

import os

GREETING = "THIS IS GRANDPA."
INCIDENT = "I waved at the security camera by the pickles and it followed me"
CONCLUSION = "so tell your mother I am famous now."
SIGN_OFF = "Love, Grandpa"


def entry_line() -> str:
    """Assemble the line and enforce the bounty caps.

    Caps: one short comedy line, at most 200 characters, one line
    only, plain ASCII so the text lands exactly as written.
    """
    line = f"{GREETING} {INCIDENT}, {CONCLUSION} {SIGN_OFF}"
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200, len(line)
    assert line.isascii()
    # Keep the specific details that make it his text, not a generic
    # grandpa joke: the pickles, the camera, and the fame claim.
    assert "pickles" in line and "security camera" in line
    assert "famous now" in line
    assert line.startswith("THIS IS GRANDPA.")
    assert line.endswith("Love, Grandpa")
    return line


def main() -> None:
    line = entry_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
