#!/usr/bin/env python3
"""Write one programmer one-liner to /output/entry.txt.

Deterministic: the exact same line on every run. No network, no
randomness, no input — the joke is fixed in this file.
"""

import os

LINE = "I left a TODO in the code in 2019. It's now the most stable part of the system."


def main():
    # Self-check the gate before writing: one line, 1-140 chars, UTF-8.
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-140")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
