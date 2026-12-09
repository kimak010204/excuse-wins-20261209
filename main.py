#!/usr/bin/env python3
"""Best Excuse Wins — one-line deadline excuse writer.

Writes a single sentence (the funniest excuse for missing a deadline)
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Stdlib only, no network, fully deterministic: the same text every run.
"""

import os

ENTRY_TEXT = (
    "I finished it on time, then my cat sat on the keyboard and "
    "submitted a 400-page PDF of the letter m."
)


def main():
    # Gate check, mirroring the official scorer: UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of writing
    # an entry the gate would refuse.
    if not 1 <= len(ENTRY_TEXT) <= 140 or not ENTRY_TEXT.strip():
        raise SystemExit("entry text fails the 1-140 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
