#!/usr/bin/env python3
"""Write one petty line to /output/entry.txt.

The Pettiest Line a Program Ever Delivered: a single line, at most
140 characters, naming the pettiest thing a piece of software has
ever done to a person.
"""

import os

LINE = "My password manager forgot my master password and emailed the reset link to the inbox locked behind that very password."


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, not only whitespace."""
    text = line.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if not text:
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"({len(text)} chars) {text}")


if __name__ == "__main__":
    main()
