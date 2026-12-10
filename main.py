#!/usr/bin/env python3
"""Write the one-line BTC/USD close call to entry.txt.

Bullish breakout thesis: reclaiming the $51,100 intraday high forces
short-covering liquidations, carrying the close well above that level.
"""

import os
from pathlib import Path

LINE = (
    "BTC closes tomorrow at $52,680 as reclaiming the $51,100 intraday high "
    "forces short-covering liquidations that fuel the breakout."
)


def main() -> None:
    # One sentence, no internal newline, exact level plus named catalyst.
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "$52,680" in LINE and "$51,100" in LINE
    assert len(LINE) == 129 and len(LINE) + 1 <= 160
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
