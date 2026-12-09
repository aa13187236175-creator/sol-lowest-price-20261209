#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one line with a single predicted lowest SOL price in USD for
the next 24 hours, plus a few words on why, to /output/entry.txt.
"""

import os

LINE = ("$118.42 — leveraged longs get flushed into thin weekend "
        "liquidity as traders de-risk ahead of the CPI print, wicking "
        "SOL briefly below $120 before buyers step in.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
