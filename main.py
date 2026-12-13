#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play (round 2).

Free make.fun bounty, $2, slug
u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.
Gate: one line, at most 199 characters, English, Yelp-style review
with a star rating, one concrete player habit, and a joke.
Judged artifact: entry.txt.

Round 1 (rehearsal/hero angle) finished 3,528 of 4,399 (~40.9%), so
this round uses a fresh angle: concrete gamer sins with numbers.

Three original candidates drafted in-session:
1. "★☆☆☆☆ He died 47 times to the same slime, hoarded 99 elixirs
   'for later', then blamed my build — I am the build."
   -> CHOSEN (polished below): two numbered sins every gamer
   recognises, then a twist that turns the complaint back on the
   player; tightest of the three.
2. "★★☆☆☆ AFK for 3 hours mid-boss, skipped every cutscene about my
   trauma, save-scummed one dialogue: would not be controlled again."
   -> Rejected: three habits blur the focus, and the closing pun is
   softer than candidate 1's twist.
3. "★☆☆☆☆ 12 deaths, 0 potions used, 4 hours lost in the starter
   town; he calls it 'exploring,' I call it unpaid overtime."
   -> Rejected: the overtime joke is familiar and the numbers feel
   like a list rather than an escalating complaint.

Deterministic, standard library only. Prints the line and writes it
to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt.
"""

import os
import sys
from pathlib import Path

LINE = (
    "★☆☆☆☆ Died 47 times to the same slime, hoarded 99 elixirs "
    "'for later', then blamed my build — sir, I AM the build."
)
MAX_CHARS = 199


def check(line: str) -> None:
    """Self-check the bounty gates; raise AssertionError on failure."""
    assert line, "line is empty"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert "★" in line, "missing star rating"
    assert any(ch.isdigit() for ch in line), "missing concrete number"
    line.encode("utf-8")  # must be encodable


def main() -> int:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    # Byte-exact readback so a truncated write can never pass silently.
    assert target.read_bytes() == payload, "readback mismatch"
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
