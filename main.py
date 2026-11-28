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

LINE = (
    "Paper jam in tray 2. I have fed 14,203 sheets without a single "
    "complaint. This one was crooked. I did not jam. You jammed me."
)


def validate_line(line: str) -> None:
    """Check the line is one non-empty line of at most 240 chars."""
    if not line:
        raise ValueError("line is empty")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 240:
        raise ValueError(f"line is {len(line)} chars, over the 240 limit")


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local-test fallback when /output is not writable.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
