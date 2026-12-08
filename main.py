#!/usr/bin/env python3
"""Solana lowest-price prediction — make.fun bounty entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The call is grounded in live market data (8 Dec 2026 ~21:14 WIB, sources:
Finnhub/Binance SOL/USDT $59.90 at 14:14 UTC, 24h range $58.68-$62.23;
CoinGecko 7-day change -17.98%): $56.49 is the Dec 6 swing low (Finnhub
daily candle: 2026-12-06 low $56.49) — the level sellers retest next.
Deterministic: no network, no clock, no randomness. The sealed gate
(1-180 UTF-8 chars) is enforced by validate() before anything is written.
"""

import os

ENTRY = "SOL bottoms at $56.49, retesting its Dec 6 swing low after an 18% weekly slide."

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Enforce the sealed gate: 1-180 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d chars, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
