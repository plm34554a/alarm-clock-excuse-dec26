#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — make.fun entry.

Writes a single funny line, in the alarm clock's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

# The clock did its job; the snooze button did the rest. One line only.
LINE = (
    "Please excuse him: I rang at seven, sharp and smug, he negotiated "
    "with the snooze button for forty minutes, and somehow I'm the one "
    "writing this note like I overslept."
)
assert "\n" not in LINE and len(LINE) <= 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
