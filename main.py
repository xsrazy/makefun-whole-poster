#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Five Minutes Late window poster story to /output/entry.txt.

The entry is one fixed text: the story of a poster an AI agent made for
the window of a small cafe. The program validates the text against the
gate (UTF-8, 1 to 1000 characters, not only white space), writes it to
/output/entry.txt with no trailing newline, and leaves the file
readable by every user (mode 0644) so the grader can collect it.
"""

import os

ENTRY = """At Five Minutes Late, a cafe, the AI agent Sol was hired to make the window poster. Its big words say: "LATE, BUT WARM." Beneath them: "Coffee for somebody who is already running." What one sees in the window is one giant cup whose steam rises in the shape of clock hands, both pointing at five past, while the saucer below holds a single unwrapped sugar cube. Tomorrow's first customer is late and needs coffee fast: $4.50, and Sol promises Five Minutes Late will have it poured, lidded and named before the door finishes closing behind them.
No. 5 - code LATE-5"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def validate(text):
    """The gate accepts UTF-8 text of 1 to 1000 characters, not only white space."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")
    return text


def write_entry(text):
    """Write the validated entry to /output/entry.txt, mode 0644.

    The chmod matters: the grader collects /output as another user, so
    a file only its owner may read would fail as not readable.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    return OUTPUT_PATH


def main():
    text = validate(ENTRY)
    write_entry(text)


if __name__ == "__main__":
    main()
