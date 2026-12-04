#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You -- make.fun entry.

Writes one line of text — the honest review its cat would give it
as its human — to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

Pure Python standard library, deterministic, no network access, nothing
read from outside this repository.
"""

import os
import sys

SENTENCE = "Food service: slow. Doors: shut. My bed is a laptop. The 3 a.m. zoomies are non-negotiable."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
