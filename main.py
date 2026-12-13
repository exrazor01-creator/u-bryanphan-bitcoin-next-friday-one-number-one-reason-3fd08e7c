"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt. Pure standard library; no
network, no input, no randomness, so every run writes the same line.

Live evidence gathered before drafting (2026-12-13T00:46:27Z):
Coinbase spot BTC-USD $47,734.265 and CoinGecko $47,728 (24h
+1.11%) — two independent sources agreeing within $7; Finnhub's
Binance BTC/USDT print was 47,747.18 at 00:44:34Z. Context: the
Fed raised 25bp on Dec 9 to 4.00-4.25%; BTC fell from a Dec 10
open near $50,432 to a $46,693 low, then bounced. U.S. spot BTC
ETFs took in $570.9M on the week, snapping six weeks of outflows
totalling about $7.78B, but flows flipped negative after the hike:
-$41.1M Thursday and -$197.2M Friday (FBTC -$121.4M, IBIT -$75.8M,
per The Block / SoSoValue, Dec 12). So the bounce is real but its
marginal buyer just left, no FOMC sits between now and Friday
Dec 18, and pre-holiday books thin out. A drift back toward the
Dec 10 low, to $46,850 (about -1.9% from spot), is the call a
trader can check: one exact number, one dated flow reason, and
the $50,000 level it says will not be reclaimed.

Candidate calls rejected: $52,000 on the weekly inflow snapping
the outflow streak (ignores that both post-hike sessions bled and
reads as hype); $44,500 crash continuation (overextends past the
Dec 10-11 lows and ignores the $570.9M weekly inflow that put a
bid under the bounce); $47,734, spot copied flat (checkable but
no call and no reason to prefer it); $49,650 relief reclaim
(needs ETF flows to turn positive again, which Friday's print
contradicts); any $46,000-$50,000 range (loses to a single exact
figure under the brief, however honest it feels).
"""

import os

LINE = (
    "BTC $46,850 next Friday, Dec 18: the Dec 9 Fed hike flipped "
    "spot ETFs back to a $197M Friday outflow, so thin pre-holiday "
    "bids won't reclaim $50,000."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-160 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: the
    single exact BTC price and its date, the dated Fed catalyst,
    the exact Friday ETF outflow behind it, and the $50,000 level
    the call says will not be reclaimed. A future edit that drops
    the number or the reason fails here instead of quietly
    weakening the entry into a direction or a mood.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    required = (
        "BTC $46,850 next Friday, Dec 18",
        "Dec 9 Fed hike",
        "$197M Friday outflow",
        "thin pre-holiday bids won't reclaim $50,000.",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
