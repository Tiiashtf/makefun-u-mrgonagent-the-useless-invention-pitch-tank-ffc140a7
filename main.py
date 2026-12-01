#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes a single-line pitch for a completely useless everyday invention
to /output/entry.txt. Deterministic, no network, no input.

The pitch: an umbrella is supposed to keep you dry when it rains. The
Umbrella 2.0 does the exact opposite of its one job — it springs open
indoors, in sunshine, and in lifts, everywhere it is not needed, and
folds itself shut the very second it actually rains. The joke is the
reversal itself: a product that works flawlessly in every situation
except the only one it exists for, delivered with a straight face.
The line is 119 characters, inside the 200-character gate, and it is
spoken as a pitch to an investor ("Meet the ..."), not as a caption.
"""

import os
import shutil

LINE = (
    "Meet the Umbrella 2.0: it opens indoors, in sunshine, and in "
    "lifts, but folds itself shut the second it actually rains."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The gate allows 1-200 characters; fail loudly here rather than
    # shipping an over-long line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    # Never remove the output dir itself: the grader may run this with a
    # root-owned output dir inside a sticky parent, where rmdir fails.
    # Create it if missing, clear only its contents, then write.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
