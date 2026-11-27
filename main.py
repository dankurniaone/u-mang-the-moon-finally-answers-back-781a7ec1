#!/usr/bin/env python3
"""The Moon Finally Answers Back.

One line, in the voice of the Moon replying at last to the wishes,
howls and late-night promises of everyone staring up at it.
Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

LINE = (
    "I am 384,400 kilometers away and I can still hear you promising "
    "to start the diet on Monday. It is Thursday. I am moving closer."
)


def main() -> None:
    # The gate: 1 to 240 characters, not only whitespace.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
