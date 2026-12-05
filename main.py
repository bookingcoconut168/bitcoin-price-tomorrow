#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning to
/output/entry.txt (or ./output/entry.txt when /output is unavailable).

The call is grounded on the live CoinGecko BTC price fetched at build time:
  BTC $43,431 USD, -12.39% in 24h, fetched 2026-12-06 02:47 +08
  (2026-12-05 18:47 UTC).
Target: Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026.

Deterministic: no network, no clock, no randomness. The program writes the
same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $42,850 for the Binance daily close at 00:00 UTC "
    "on 7 December. The 12.4% flush broke support and set off a "
    "long-liquidation cascade, and with no bid stepping in, forced "
    "selling drags the close down toward the flush low."
)


def main() -> None:
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY_TEXT)
            print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
