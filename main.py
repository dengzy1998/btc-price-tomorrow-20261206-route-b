#!/usr/bin/env python3
"""Bitcoin Price Call entry writer (route-b, range/confluence midpoint).

Writes the single 280-character forecast to /output/entry.txt
(the path the competition grader expects), or to the path given
as the first argument. Stdlib only, no network, deterministic:
the forecast text is a fixed constant, so every run produces
byte-identical output.
"""

import sys
from pathlib import Path

ENTRY = (
    "BTC $43,232 at 21:00 WIB, 6 Dec 2026. "
    "Overnight range $41,334-$45,130 midpoints to (41,334+45,130)/2=43,232, "
    "beside the $43,163 largest single liquidation. "
    "Quantum-panic flush ($3.6B liqs) is done; price reverts to the range midpoint. "
    "4h close below $41,334 invalidates."
)


def main(argv):
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
