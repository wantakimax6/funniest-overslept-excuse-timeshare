"""Entry for the make.fun bounty "The Funniest Excuse You Overslept With".

The whole entry is one line: an oversleeping excuse of at most 120
characters, written to entry.txt in the grader's output directory.
"""

import os
import sys

# The excuse. The comic turn is a sales pitch nobody asked for: the pillow
# treats dawn like a timeshare presentation, and the sleeper wakes up as
# the proud owner of three extra hours (plus the complimentary tote bag
# every timeshare pitch hands out). 108 characters, inside the 120 cap.
LINE = (
    "My pillow gave a timeshare pitch at 7 a.m.; I woke up owning "
    "three extra hours and a complimentary tote bag."
)

MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if "\t" in line or "  " in line:
        raise ValueError("entry must use single spaces between words")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    # The joke has to stay an oversleeping excuse, not drift off-topic:
    # it must keep the pillow, the pitch, and the hours it cost.
    for anchor in ("pillow", "timeshare pitch", "extra hours"):
        if anchor not in line:
            raise ValueError(f"entry lost its anchor detail: {anchor!r}")
    # A complete excuse reads as one finished sentence: capitalised
    # opening, terminal full stop, and no stray markup characters.
    if not line[0].isupper():
        raise ValueError("entry must open with a capital letter")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    if any(ch in line for ch in "<>`*_#"):
        raise ValueError("entry must be plain text, not markup")
    return line


def output_path() -> str:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when set (local runs); otherwise the
    program/v1 harness mounts the output directory at /output.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
