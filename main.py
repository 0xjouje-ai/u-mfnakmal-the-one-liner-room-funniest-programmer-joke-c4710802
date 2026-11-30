#!/usr/bin/env python3
"""Write one programmer one-liner to /output/entry.txt.

Deterministic: the exact same line on every run. No network, no
randomness, no input — the joke is fixed in this file.
"""

import os

LINE = "I fixed it in prod at 3am. I have no memory of how. Neither does git blame."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
