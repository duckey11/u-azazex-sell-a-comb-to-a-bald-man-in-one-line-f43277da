#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line to /output/entry.txt.

The pitch is played dead straight: the comb is sold as a back
scratcher, priced at two dollars, aimed at the one spot on the
buyer's back he can never reach. The bald head is simply skipped.
"""

import os

ENTRY = (
    "For $2, this comb skips your head entirely and scratches "
    "the one spot on your back you can never reach."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.mkdir(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
