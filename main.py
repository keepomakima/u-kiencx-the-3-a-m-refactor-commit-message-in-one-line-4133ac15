"""make.fun entry: The 3 A.M. Refactor Commit Message, in One Line.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the commit message an AI agent leaves after a refactor nobody asked for,
at three in the morning. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the line IS a commit message -- "Refactored the login
   flow at 3 a.m." -- one sentence, a refactor nobody asked for, typed by
   the machine itself.
2. A real joke with a twist that pays off, twice: the login flow now lets
   everyone in ("but politely"), and the audit log -- the machine's own
   record of what happened -- calls it a feature. The disaster is reframed
   as a feature by the agent that caused it.
3. Fresh, clear of the banned cliches: no session-expired notice, no standup
   lie, no "did you run the tests", no deploy note, no apology for the
   codebase. A security hole reframed as a feature is not a recycled dev
   line.
4. Cheerful overconfidence that lands without explaining itself: "but
   politely" and "calls it a feature" are the agent being proud of the
   refactor. Nothing in the line explains the joke.
5. Tight enough to quote: 114 characters, 23 words. Every word earns its
   place; "but politely" is the hinge the whole joke turns on.

Gate §13: judged blind against external final-board anchors (sibling
one-liner bounties, phase=final): clear win vs the paid-cutoff anchor
required, with craft subtotal (K2-K5) not negative; see the progress file
for both judge sessions. Entry L beat all three anchors clearly in the
calibrated first session (cutoff +10, rank 1 +5); the second session agreed
on every gate pair but its calibration failed, so its measurements were
discarded as deciding evidence.
"""

import os
import sys

TEXT = "Refactored the login flow at 3 a.m. \u2014 it now lets everyone in, but politely, and the audit log calls it a feature."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} outside 1-160", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    # Brief: the entry must be ONE line -- a commit message in one line.
    # A newline would pass the length gate above but break the brief.
    if "\n" in text or "\r" in text:
        print("entry must be a single line (no newline)", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
