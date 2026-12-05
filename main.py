#!/usr/bin/env python3
"""make.fun entry: One Line Only -- Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The review text is fixed; the program only copies it into the file
the harness grades. Standard library only, no network, no input.
"""

from pathlib import Path
import os

REVIEW = "Food service: slow. Doors: shut. My bed is a laptop. The 3 a.m. zoomies are non-negotiable."

FILE_NAME = "entry.txt"
MOST_CHARS = 120


def output_path() -> Path:
    """Build the entry.txt path and make sure its folder exists."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / FILE_NAME


def check_review() -> None:
    """Refuse to write anything longer than the one-line limit."""
    text = REVIEW.strip()
    if not text or len(text) > MOST_CHARS:
        raise ValueError("review must be between 1 and 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")


def write_review() -> Path:
    """Write the review out and say where it landed."""
    check_review()
    target = output_path()
    target.write_text(REVIEW, encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {target} ({len(REVIEW)} characters)")
    return target


def run() -> int:
    write_review()
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
