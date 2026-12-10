#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A program/v1 entry for make.fun's bounty
u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.

Writes one short letter to /output/entry.txt. The letter is
1-500 UTF-8 characters, not only white space, as the gate requires.
Stdlib only, no network, no secrets, no input files.
"""

import os

LETTER = """Dear Future Me,

Remember the night you sold your last ETH at 2 a.m. to make rent, then watched it triple by spring? Needing the money was not the mistake. The mistake was pretending you had not already decided to sell months earlier, and calling it timing the market.

From now on: decide the exit before you buy, write it down, and let the number speak when fear starts talking.

Keep this one. Don't sell the lesson with the coin.

— Me"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = LETTER.strip() + "\n"
    if not (1 <= len(text) <= 500):
        raise SystemExit(f"letter is {len(text)} characters, must be 1-500")
    if not text.strip():
        raise SystemExit("letter is only white space")

    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
