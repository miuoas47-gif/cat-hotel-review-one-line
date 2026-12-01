#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes a single brutally honest one-line review of a cat hotel to
$ENTRY_OUTPUT, $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt.
Deterministic: the same review every run, no arguments, no network.
"""

import os
import sys

REVIEW = (
    "One star: my 'suite' was a laundry basket, the minibar was a "
    "single stale kibble, and the concierge hissed at me for breathing "
    "too loudly."
)
# The review is a fixed string on purpose: the grader runs the entry
# twice and the two runs must produce byte-identical output.


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
