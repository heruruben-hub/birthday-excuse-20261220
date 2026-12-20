#!/usr/bin/env python3
"""The Dream Gift — one-line excuse for forgetting a birthday.

Writes exactly one line (1-200 characters) to /output/entry.txt,
falling back to out/entry.txt when /output is not writable.
"""

import os

ENTRY = (
    "Sorry, I remembered at 3 a.m., bought you a gift in a dream, "
    "woke up proud of myself, and spent all day waiting for your thank-you text."
)


def _write(path: str) -> None:
    """Write ENTRY plus a trailing newline to ``path`` (UTF-8)."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        _write(path)
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = os.path.join("out", "entry.txt")
        _write(path)

    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {path})")


if __name__ == "__main__":
    main()
