#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — entry program.

Writes the review to /output/entry.txt and prints it to stdout.
Deterministic: the same single line on every run. Python 3.13, stdlib only.
The entry is one sentence of 158 characters, inside the 240-character gate.
"""

import os

LINE = "Five stars for the room \u2014 a silent grey hall lit only by Earthlight \u2014 minus one because the tasting menu is, literally, the floor, and the floor is grey dust."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
