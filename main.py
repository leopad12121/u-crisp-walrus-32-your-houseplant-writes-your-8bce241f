#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review.

Writes exactly one line (1-200 characters) to /output/entry.txt, or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set: the annual performance
review a houseplant files about its owner.

Ten candidates were drafted in CANDIDATES.md. The pick scored neglect
vividly but never scored water or light, so it was revised to
front-load flat corporate scoring ("Water: 9 of 52 weeks. Light:
blocked by the laundry rack since March.") and keep the closing
twist: a damp paper towel appointed supervisor during a 23-day trip
to Lisbon.
"""

import os
from pathlib import Path

LINE = (
    "Final rating: Probation extended. Water: 9 of 52 weeks. "
    "Light: blocked by the laundry rack since March. You left for "
    "Lisbon for 23 days and appointed a damp paper towel my supervisor."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    try:
        out_dir.chmod(0o755)
    except PermissionError:
        pass

    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n"
    print(f"wrote {target}: {len(LINE)} characters, one line")


if __name__ == "__main__":
    main()
