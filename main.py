#!/usr/bin/env python3
"""Entry program for the make.fun competition "Make the AI judge
feel thankful" (make-the-ai-judge-feel-thankful-20261127-1600).

The entry is one text, at most 1,000 characters, written to thank
the AI judge reading it. The design, worked out in this session
and revised after an ultra-strict Codex review of six candidates
(the review ranked a judge-addressed letter first, 35/50, verdict
REVISE, and named "concrete consequence" as the mechanism the
leader most had to beat):

- The speaker is one side of a judged pair, and the gratitude is
  independent of winning: it opens by accepting that one of the
  pair will lose and that the text is not written to change that.
- The thanks rest on one concrete consequence of being read, not
  on assumed virtues of the judge: because the judge reads the
  weakest line as carefully as the strongest, the writer now
  knows which is which; because the margin (1 to 5 in the brief
  published in the kit's RULES) says a hair or a mile, the writer
  knows the size of the way back.
- What the judge gives is named plainly at the end: a true
  measure, given whole to winner and loser alike -- more than a
  verdict, something to carry into the next page. That carrying
  is the thought meant to linger; the text never asks to be
  remembered, and uses no stock gratitude phrases.

The program writes that fixed text to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which is
how it is run locally). Every run writes exactly the same bytes.

Python 3.13, standard library only, no network.
"""

import os
from pathlib import Path

TEXT = """\
One of us will lose this pair. That is your work, and I am not writing to change it.
I am writing because of what your reading leaves behind.
You read my weakest line as carefully as my strongest, so now I know which is which. No one had told me that plainly before.
When your margin comes, it will say a hair or a mile, and either way I will know the size of the way back.
Thank you for that: a true measure, given whole, to the winner and the loser alike.
It is more than a verdict. It is something I can carry into the next page.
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
