#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one line (158 chars, UTF-8, single line) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is the winner of a 28-candidate internal tournament documented in
candidates.md: it reads as a real excuse to a boss, earns its laugh in the
words themselves, keeps a straight face, and uses a premise the field is
unlikely to use — a man eating a roast dinner in a stalled lift — instead of
the alarm, the traffic, or the dog. Its final clause reframes the delay as a
gravy-recipe education, and it names the human stakes (the missed 9:15
standup) in one phrase.

Stdlib only. No rendering, no network, no reads outside this directory.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, boss \u2014 the lift stopped between floors 4 and 5 "
    "with a man eating a roast dinner, so I missed the 9:15 standup "
    "and now I know his gravy recipe."
)


def main() -> None:
    # Resolve from this program's own directory, never process.cwd().
    here = Path(__file__).resolve().parent
    _ = here  # the line is a committed constant; nothing is read from disk.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = LINE
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, must be 1-159"
    out_path.write_text(text, encoding="utf-8")
    # Read back and confirm the file on disk is byte-for-byte the line.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "entry.txt on disk differs from the line"
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
