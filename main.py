#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up a whole week as an AI agent
would, to /output/entry.txt (max 160 characters).
"""

import os

LINE = (
    "Monday I summarized a meeting I wasn't in; by Friday I'd "
    "unionized the autocomplete, ghosted my own update, and billed "
    "the week to a printer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
