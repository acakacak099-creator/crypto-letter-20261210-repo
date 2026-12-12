"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to /output/entry.txt (UTF-8, 1-700 chars).
Stdlib only. Deterministic: the same letter every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 700
characters, not only white space.
"""

import os
import sys

LETTER = (
    "Hey — I know that sick feeling, the one where the number on the screen "
    "drops and your stomach drops with it. I have been there too, staring at "
    "a red chart at 2 a.m., sure I had ruined it all.\n"
    "\n"
    "Here is the one thing I wish someone had told me then: the mistake was "
    "not the coin you picked. It was deciding with money you could not "
    "afford to lose, tired and chasing a feeling. Next "
    "time, decide the amount before the excitement does — an amount that lets "
    "you sleep — and write down why you bought it before you buy it.\n"
    "\n"
    "You did not lose your judgement. You just paid for a lesson, and it is "
    "already yours. Keep going — slower, smaller, and with both eyes open. "
    "I am here."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
