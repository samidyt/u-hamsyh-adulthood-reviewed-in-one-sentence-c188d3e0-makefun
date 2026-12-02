#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, standard library only, no network.
"""

import os
import sys

# Candidate lines drafted for this bounty (all <= 25 words, <= 160 chars).
CANDIDATES = [
    # Payday arc: the excitement dies fast, then the bills arrive. The
    # "mysterious subscription" is the wince — everyone has one.
    "Would not recommend: payday excitement lasts twelve minutes, then "
    "rent, bills, and a mysterious subscription eat the rest.",
    # Subscription-as-product angle: sleep sold separately, childhood's
    # free trial ended without warning.
    "One star: nobody mentioned the subscription renews monthly, the "
    "sleep is sold separately, and the free trial of childhood ended "
    "without warning.",
    # Freedom, priced: five stars for the idea, one star for the reality
    # of choosing which bill to pay late.
    "Five stars for the freedom, one star because freedom mostly means "
    "choosing which bill to pay late and eating dinner standing up.",
    # Sunday-evening dread, review voice: the weekend's return policy
    # is the joke.
    "Two stars: the weekend has no return policy, Sunday evening feels "
    "like a loading screen, and Monday ships whether you're ready or not.",
]

# Chosen entry: the payday line. It names the most universal adult
# experience (payday -> rent -> bills), keeps the store-review voice
# ("Would not recommend"), and lands the joke on a specific, true detail
# everyone recognises — a subscription you don't remember buying. 22 words.
# Revised from the draft: "a mysterious subscription" was vague; naming
# the forgotten purchase is the wince. "About twelve minutes" reads like
# a real reviewer's estimate instead of a made-up exact number.
ENTRY = (
    "Would not recommend: payday excitement lasts about twelve minutes "
    "before rent, bills, and a subscription I don't remember buying eat "
    "the rest."
)


def main() -> int:
    text = ENTRY
    words = text.split()
    if not (1 <= len(words) <= 25):
        print(f"entry is {len(words)} words, must be 1-25", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {len(words)} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
