#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Live snapshot checked 2026-12-13 (Asia/Jakarta morning):
BTC traded near $47,715 after a weekend range capped below $48,300,
while U.S. spot Bitcoin ETFs had just taken in about $571 million for
the week, ending six straight weeks of outflows totalling $7.78 billion.

Candidate lines drafted before choosing the entry:
1. ETF reversal: dip buyers return after the six-week outflow streak.
2. Friday ETF outflow: the $197 million Friday exit caps the bounce.
3. Overhead supply: trapped buyers above $50,000 sell every rally.
4. PPI catalyst: Tuesday's U.S. producer-price print reprices the Fed path.
5. Bank of Japan catalyst: Friday's BoJ decision squeezes yen-funded risk.
6. Short covering: reclaiming $48,300 forces shorts to chase toward $50,000.

The ETF reversal won: it is the freshest hard flow number, it names one
mechanism only, and a $49,240 print sits above the weekend high without
pretending the $50,000 supply shelf has already cleared.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC, Friday Dec. 18: $49,240 - U.S. spot ETFs took in $571M last week, "
    "ending six weeks of $7.78B outflows; dip buyers now set the floor."
)


def validate(entry: str) -> None:
    """Hold the line to the gate: one line, 1-160 chars, dated, exact."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("entry must be a single trimmed line")
    if "Friday Dec. 18" not in entry or "$49,240" not in entry:
        raise ValueError("entry must carry the dated exact dollar call")
    entry.encode("ascii")  # clean bytes for every judge and gate


def main() -> None:
    validate(ENTRY)
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
