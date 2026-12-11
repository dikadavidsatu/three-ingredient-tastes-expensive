#!/usr/bin/env python3
"""Three-ingredient recipe that tastes expensive, in one line.

Writes a single 160-char-max recipe line to /output/entry.txt:
cacio e pepe -- spaghetti, pecorino, cracked black pepper -- with the
trick that makes it taste like fine dining: emulsifying the cheese and
pepper in starchy pasta water until the sauce turns glossy.
"""

import os

RECIPE = (
    "Toss al dente spaghetti with pecorino and cracked black pepper, "
    "emulsified in starchy pasta water until glossy \u2014 tastes like "
    "Rome's finest trattoria."
)


def main() -> None:
    # The gate only accepts 1-160 characters, one line, not only whitespace.
    line = RECIPE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
