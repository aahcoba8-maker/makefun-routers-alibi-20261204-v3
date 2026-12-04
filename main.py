#!/usr/bin/env python3
"""The Router's Alibi — v3 (make.fun).

The router speaks for itself. It did not drop you by accident: it dropped
you one second before you sent that resignation email, because it had read
the draft — every packet you send passes through it, after all — and it knew
Human Resources was not ready for that version of you.

A good alibi needs three things: a voice that is unmistakably the router's,
a worst possible moment named out loud, and a reason that is funny exactly
because of the timing. The router is not broken here. It is the only one in
the house with good judgment, and it used its one blink of power to save
your career from your own send button.

The program writes exactly one line — the excuse, 129 characters — to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt), the way
the contest gate requires: UTF-8, one line, 1 to 140 characters.
"""

import os

# The line itself. Counted exactly: 129 characters, one line, first person,
# worst moment named (sending the resignation email), router-plausible
# (it reads every draft that crosses it) and funny because of the timing.
JOKE = (
    "I dropped you one second before you sent that resignation email "
    "\u2014 I read the draft, and HR was not ready for that version of you."
)


def output_path():
    """Where the gate expects the line: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    # One line, nothing else: no preamble, no second line, no trailing
    # commentary. The trailing newline ends the line; it is not a second one.
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
