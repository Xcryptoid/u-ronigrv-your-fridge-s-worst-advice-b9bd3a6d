#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one-line entry.

Writes a single line of terrible advice from a smart home device
(the video doorbell) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

# Why this line:
# - The speaker is the video doorbell itself, advising its owner: the
#   device's own voice, honestly trying to help.
# - The twist lands on the last words: three visits in one day turn a
#   stranger into "basically family", so the terrible advice (leave the
#   door unlocked) follows from the doorbell's own logic.
# - It stays one tight line with no setup and no second sentence
#   explaining the joke, and it avoids the worn milk / crumbs /
#   batteries / wifi gags in favour of a specific, unexpected situation.

ENTRY = "Leave the door unlocked for the delivery driver \u2014 he's been here three times today, so at this point he's basically family."
MIN_CHARS = 1
MAX_CHARS = 280


def main():
    line = ENTRY
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
