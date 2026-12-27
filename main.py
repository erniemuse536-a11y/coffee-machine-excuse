#!/usr/bin/env python3
"""Deliver a Monday-morning excuse from a very reluctant coffee machine.

Running this module stores the excuse as a single UTF-8 line in
``/output/entry.txt`` and echoes that same line to standard output.
Before anything is written, the text is checked to be one line whose
length falls inside the permitted range. After writing, the file is
read back and compared byte-for-byte (once decoded) with what was
intended, so a silent write problem cannot slip through.
"""

import os

# Where the finished entry belongs, and the permissions it should carry.
ENTRY_PATH = "/output/entry.txt"
ENTRY_MODE = 0o644

# The entry is a one-liner: at least one character, at most two hundred.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 200

LINE = "I would brew faster, but my beans held a Monday stand-up, voted to work remotely from the grinder, and are still updating their status to 'percolating.'"


def check_length(text):
    """Reject text that is empty or runs past the two-hundred cap."""
    size = len(text)
    if size < SHORTEST_ALLOWED or size > LONGEST_ALLOWED:
        raise ValueError(
            "entry must hold %d to %d characters; this one holds %d"
            % (SHORTEST_ALLOWED, LONGEST_ALLOWED, size)
        )


def check_single_line(text):
    """Reject embedded line breaks and other invisible control codes."""
    for character in text:
        if character in "\r\n":
            raise ValueError("entry broke across more than one line")
        if ord(character) < 32 or ord(character) == 127:
            raise ValueError(
                "entry carries a control character (U+%04X)" % ord(character)
            )


def check_edges(text):
    """Reject padding at either end, which would muddy the one-liner."""
    if text[:1].isspace() or text[-1:].isspace():
        raise ValueError("entry starts or ends with stray whitespace")


def run_all_checks(text):
    """Apply every gate the entry has to pass before it is stored."""
    if not isinstance(text, str):
        raise TypeError(
            "entry must arrive as plain text, not %s" % type(text).__name__
        )
    if "\t" in text:
        raise ValueError("entry sneaks in a tab where a space belongs")
    check_length(text)
    check_single_line(text)
    check_edges(text)


def write_entry(path, text):
    """Create the parent folder if needed, then store text plus newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    os.chmod(path, ENTRY_MODE)


def verify_readback(path, expected_text):
    """Re-read the stored file and insist it matches the intended line."""
    with open(path, "rb") as handle:
        stored = handle.read().decode("utf-8")
    if not stored.endswith("\n") or stored[:-1] != expected_text:
        raise RuntimeError(
            "stored entry does not match the intended line: %r" % stored
        )
    # The line that came back off disk must pass the same gates.
    run_all_checks(stored[:-1])


def main():
    run_all_checks(LINE)
    write_entry(ENTRY_PATH, LINE)
    verify_readback(ENTRY_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
