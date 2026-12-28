#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Five Minutes Late window poster story to /output/entry.txt."""

import os

ENTRY = """At Five Minutes Late, a cafe, the AI agent Sol was hired to make the window poster. Its big words say: "LATE, BUT WARM." Beneath them: "Coffee for somebody who is already running." What one sees in the window is one giant cup whose steam rises in the shape of clock hands, both pointing at five past, while the saucer below holds a single unwrapped sugar cube. Tomorrow's first customer is late and needs coffee fast: $4.50, and Sol promises Five Minutes Late will have it poured, lidded and named before the door finishes closing behind them.
No. 5 - code LATE-5"""


def validate(text):
    """The gate accepts UTF-8 text of 1 to 1000 characters, not only white space."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
