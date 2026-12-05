"""Rapid BTC Call Sprint entry: one-line BTC price call, 1-160 chars.

Rebuilds the call from named parts so the reasoning stays readable:
direction (the bounce), reason (oversold flush + short cover), caveat
(the fade; the low was capitulation, not a trend).
"""

import os

DIRECTION = "Bitcoin bounces to $48,500 by Sunday"
REASON = "oversold after a 13% flush, shorts cover into the weekend"
CAVEAT = "then fades; $46,000 was capitulation, not a trend."

SEP = " \u2014 "  # em dash with spaces, as the competition's one-liner style

LINE = SEP.join([DIRECTION, REASON, CAVEAT])

assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
