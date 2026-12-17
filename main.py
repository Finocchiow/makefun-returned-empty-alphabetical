#!/usr/bin/env python3
"""Write one polite production-deletion note to /output/entry.txt.

The comedy is the gap: a borrowed library book returned empty, and
the tiny, twice-alphabetised list offered as compensation.
"""
import os
from pathlib import Path

LINE = (
    "I am returning production in worse condition than I borrowed it: "
    "empty. I am so sorry. I have written down every table I remember, "
    "in alphabetical order, twice."
)


def check_line(line: str) -> str:
    """Return the line unchanged when it fits the one-line gate.

    The gate is 1-200 characters on a single line, so the apology
    has to land in one breath: borrowed, empty, sorry, and the
    alphabetical list written twice as the only compensation.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"{len(line)} characters: {line}")


if __name__ == "__main__":
    main()
