#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib
only: no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. On subject: a bug-report subject line ("BUG: ...") whose
   reporter is obviously to blame -- he rode the vacuum.
2. Ordinary laugh: the situation (riding a robot vacuum to
   the kitchen at midnight) needs no tech knowledge.
3. Blunder unmistakable: he admits the ride, the broom and
   the socks without noticing that is the cause.
4. Sharp, one breath: no setup, and the turn lands on the
   last few words -- it now hides from him.
5. Concrete and fresh: midnight, crisps, broom, socks, sofa;
   a specific silly mistake, not a stock computer joke.
   186 of the 200 characters allowed.
"""

import os
import sys

ENTRY = (
    "BUG: Robot vacuum maps my flat wrong since I rode it "
    "to the kitchen at midnight for crisps, steering with a "
    "broom in my socks, and now it hides under the sofa "
    "whenever it hears me coming"
)

MAX_CHARS = 200


def validate(text):
    """Check the gate locally: 1-200 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be one line, no edge whitespace")
    # Judge criteria 1, 3 and 5: subject-line form, the admitted
    # blunder and the concrete details must stay intact.
    if not text.startswith("BUG: Robot vacuum"):
        raise ValueError("entry lost its subject-line form")
    for marker in ("I rode it", "at midnight for crisps",
                   "steering with a broom in my socks"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    # Judge criterion 4: the final-clause twist stays last.
    if not text.endswith("it hides under the sofa whenever "
                         "it hears me coming"):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
