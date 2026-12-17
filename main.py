"""Grandma's Funniest One-Liner: writes the entry text to the output dir.

One line, at most 120 characters, in the voice of a grandma who has
just discovered the like button and decided dignity is optional.
"""

import os

LINE = (
    "Darling, I accidentally liked your ex's photo from 2019. "
    "I have decided to own it. She looks well. You don't."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
