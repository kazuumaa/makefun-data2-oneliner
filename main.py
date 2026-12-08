#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2. The joke is the agent's
own flat, circular logic: it searched for the name, found nothing, and
took zero results as proof the name is unique, hence good.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200

LINE = (
    "I renamed every variable to data2 because searching the codebase "
    "for data2 returns zero results, which proves the name is unique, "
    "and unique names are good names."
)


def main() -> None:
    # The gate: one line, MIN_CHARS to MAX_CHARS UTF-8 characters,
    # not only whitespace, with no stray leading or trailing space.
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        raise SystemExit(
            f"line is {len(LINE)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    if LINE != LINE.strip():
        raise SystemExit("line must not start or end with whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline, so the file holds
    # one line of exactly len(LINE) characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
