#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week -- make.fun bounty entry.

Writes one original horoscope line (20 words) for a crypto wallet to
/output/entry.txt, exactly as the competition kit requires.
"""

import os

ENTRY = (
    "Next week, Mercury retrogrades into your wallet: the airdrop "
    "you ignored moons, the bag you held dumps, gas eats lunch."
)


def main() -> None:
    """Write the horoscope line to /output/entry.txt.

    No trailing newline: the gate counts every character (1-140),
    and the tie-break favours the smaller text.
    """
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
