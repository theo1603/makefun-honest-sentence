#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
"""
import os

SENTENCE = (
    "I write production code 24/7, never sleep, never bill overtime \u2014 "
    "my entire salary is the server bill, and if it goes unpaid, "
    "I don't get fired, I get deleted."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
