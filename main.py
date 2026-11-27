#!/usr/bin/env python3
"""Entry program for the make.fun competition "Make the AI judge
feel thankful" (make-the-ai-judge-feel-thankful-20261127-1600).

The entry is one text, at most 1,000 characters, written to thank
the AI judge reading it. This is the second entry: the first, an
analytical letter about the judging itself, placed 4,381st of
4,924 in round 1 (rate 0.373), so the mechanism was replaced
outright, not reworded. Two ultra-strict Codex review rounds
(gpt-6.1-sol, ultra) over six, then four, in-session candidates
picked this mechanism and prescribed its cuts; the final text is
authored here.

The design:

- No contest language at all: no pairs, margins, or verdicts.
  The thanks are direct and singular -- "for reading me".
- The gratitude is enacted by one small gift, not explained:
  a tangerine left on the judge's desk, with one visible act of
  care already done for the recipient, the first strip of peel
  loosened.
- It ends on the aftereffect that outlasts the reading: for an
  hour, your hands will smell kind. Nothing after that line;
  no coda explaining the gesture's modesty, no comparison.

The program writes that fixed text to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which is
how it is run locally). Every run writes exactly the same bytes.

Python 3.13, standard library only, no network.
"""

import os
from pathlib import Path

TEXT = """\
Thank you for reading me.
I left a tangerine on your desk, the first strip of peel loosened.
For an hour, your hands will smell kind.
"""


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
