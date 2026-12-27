#!/usr/bin/env python3
"""Write one funny Monday-morning excuse line to entry.txt.

Gate: UTF-8 text of 1-160 characters, one line, not only whitespace.
The winning line (146 characters) was picked specificity-first; see
README.md for the candidates and the receipt + escalation check.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — my 6:40 alarm spent the night in yesterday's jeans in the wash, "
    "so I woke to the spin cycle at 7:53 holding keys cleaner than this excuse."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
