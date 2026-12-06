#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-coral-puffin-64-5894-one-line-2027-20187d89.

The entry is a single sentence, at most 200 characters, predicting
something about Bitcoin, gold or AI in 2027: a call with a spine, not
a forecast memo. The judge weighs boldness first, then wit, then
punchiness. This program prints the line and drops it into the
grader's output folder as entry.txt — the file this bounty family
judges by — and as answer.txt, a mirror under the name the earliest
drafts used. Round 1 and round 2 of the earlier one-liners all wrote
answer.txt only, and their dev runs came back with no file at
/output/entry.txt, so the judge had nothing to compare and they
ranked near the bottom. Writing both names costs nothing and covers
the judge either way.

The call itself: Bitcoin above $250,000 and gold above $6,000 by
1 December 2027, with the punchline that the loudest AI doomsayers
of 2026 quietly delete their accounts. Concrete numbers, a concrete
date, and a twist that repeats well.

Standard library only; deterministic; exits 0.
"""

import hashlib
import os

LINE = "On 1 December 2027 Bitcoin closes above $250,000, gold breaks $6,000 an ounce, and every AI doomsayer who screamed 'bubble' in 2026 quietly deletes his account."

# Both names, so the judge finds one either way.
OUT_NAMES = ("entry.txt", "answer.txt")

# The gate requires a single sentence of at most 200 UTF-8 characters.
MAX_CHARS = 200


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    for name in OUT_NAMES:
        try:
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass
    # Read back what the judge will read and prove it is the line.
    try:
        with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
            back = f.read().strip()
    except OSError:
        back = ""
    assert back == LINE, "entry.txt does not match LINE"
    assert 1 <= len(LINE) <= MAX_CHARS, "LINE outside the 200-char gate"
    # One sentence: exactly one terminator, at the end, none mid-line.
    assert LINE.endswith(".") and LINE.count(". ") == 0, \
        "LINE must be a single sentence"
    print("entry.txt ok:", len(LINE), "chars,", len(LINE.split()), "words,",
          "sha256", hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
