#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line of UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt:
the funniest one-line excuse for replying "k" to a heartfelt
three-paragraph message. Standard library only, deterministic.
"""
import os

LINE = (
    "My phone died halfway through my reply, and when it came back to life "
    "autocorrect had already sent 'k' \u2014 your three paragraphs deserved a "
    "eulogy, not a single letter."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
