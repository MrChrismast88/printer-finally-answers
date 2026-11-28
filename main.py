#!/usr/bin/env python3
"""Entry for make.fun competition
u-mang-the-printer-finally-answers-8fbf0907:
"The Printer Finally Answers".

Writes the office printer's one-line comeback to the paper jams,
the cryptic error codes and the thumps to the output path
given by the MAKEFUN_OUTPUT_DIR environment variable
(default: /output/entry.txt).

Pure Python 3 standard library, no network, no file reads,
fully deterministic: the same line every run.
"""

import os

MAX_CHARS = 240

LINE = (
    "Paper jam in tray 2. I have fed 14,203 sheets without a single "
    "complaint. This one was crooked. I did not jam. You jammed me."
)


def validate_line(line: str) -> None:
    """Check the line is one non-empty line of at most MAX_CHARS."""
    if not line:
        raise ValueError("line is empty")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")


def write_line(path: str) -> str:
    """Write LINE to path, then read it back and verify it round-trips."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written file does not match the line")
    return path


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = write_line(os.path.join(out_dir, "entry.txt"))
    except OSError:
        # Local-test fallback when /output is not writable.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = write_line(os.path.join(out_dir, "entry.txt"))
    print(f"{LINE} ({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
