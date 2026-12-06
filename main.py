#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one line roasting a messy codebase to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only: the grader's sandbox ships no third-party
packages, so this program imports nothing beyond os and pathlib.
No network, no input files: the line is a constant, so every run
produces byte-identical output, and the file holds exactly the roast
with no trailing newline — 120 characters, inside the 1-180 gate.

Why this line: a reversal ("didn't pay off — refinanced") turns one
specific, developer-recognised flaw — technical debt consolidated
into a single giant file — into the joke, and the filename
final_final_v2.py is the callback that closes it. No second sentence,
no filler, no vague insult.
"""

import os
from pathlib import Path

ROAST = (
    "My codebase didn't pay off its technical debt \u2014 it refinanced "
    "it into a single 3,000-line file called final_final_v2.py."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
