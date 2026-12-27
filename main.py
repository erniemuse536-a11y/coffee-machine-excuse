#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being
Slow on Monday.

Writes one line (1-200 characters) giving the coffee machine's excuse
for its slow Monday brewing, to /output/entry.txt as UTF-8 text.
"""

import os

LINE = (
    "I would brew faster, but my beans held a Monday stand-up, voted "
    "to work remotely from the grinder, and are still updating their "
    "status to 'percolating.'"
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line length must be 1-200, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text != text.strip() or not text.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line must not contain control characters")
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        content = f.read().decode("utf-8")
    if content != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    validate(content.rstrip("\n"))
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
