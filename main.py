"""Rapid BTC Call Sprint entry: one-line BTC price call, 1-160 chars."""

LINE = "Bitcoin bounces to $48,500 by Sunday \u2014 oversold after a 13% flush, shorts cover into the weekend \u2014 then fades; $46,000 was capitulation, not a trend."

if __name__ == "__main__":
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
