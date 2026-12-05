#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one tight line on where Bitcoin goes next.

Writes a single committed price call (one sentence, <=160 chars) to
/output/entry.txt. Deterministic: no input, no network, no randomness,
no environment reads.
"""
import os

LINE = (
    "Bitcoin reclaims $48,000 by December 8: the $4B liquidation flush "
    "wiped out leveraged longs, forced sellers are spent, and dip buyers "
    "defend the $42,000 low."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
