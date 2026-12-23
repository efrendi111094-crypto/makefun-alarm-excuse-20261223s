"""Entry for the funniest excuse your alarm clock gave for not waking you.

The clock pleads self-defence: it rang at 6:30, got called a liar by
a sleeping owner, and was snoozed 4 times. After that, taking one
morning off from being hated sounds less like failure and more like
a workplace grievance finally being filed.

Deterministic and standard-library only. Writes one line to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set, after
checking the 160-character maximum.
"""

from __future__ import annotations

import os
from pathlib import Path

LIMIT = 160
LINE = (
    "I rang at 6:30, you called me a liar in your sleep and snoozed "
    "me 4 times — so today I took a day off from being hated."
)


def main() -> int:
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line is {len(LINE)} characters, limit is {LIMIT}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
