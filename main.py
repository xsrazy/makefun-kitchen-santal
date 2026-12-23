#!/usr/bin/env python3
"""Kitchen perfumery entry: an inspired-by Santal 33 formula.

Writes the formula to /output/entry.txt exactly as specified:
777 characters, no trailing newline, deterministic on every run.
"""

import os

ENTRY = "\n".join(
    [
        "Santal 33, Inspired (20 g concentrate)",
        "Top: cardamom oil 0.6 g, violet accord 1.0 g.",
        "Heart: iris accord 2.4 g, papyrus (cypriol) oil 1.2 g, leather accord 1.8 g.",
        "Base: sandalwood fragrance oil 8.0 g, cedarwood oil 3.0 g, ambroxan 10% solution 2.0 g.",
        "Total concentrate 20.0 g. Dilute 3.6 g concentrate + 16.4 g perfumer's alcohol for 20 g at 18%.",
        "Weigh oils into glass, swirl 1 minute, add alcohol slowly, cap and shake 30 seconds. Label/date; macerate 14 days cool/dark, shake daily week 1, rest 2 days, decant off sediment. If cloudy, rest another week; never add water.",
        "Safety: use skin-safe IFRA-compliant materials; patch-test one spray inner elbow, wait 24 hours; stop if redness/itching/burning. Keep from eyes, broken skin, children, flames; obey lower supplier maximum.",
    ]
)


def main() -> None:
    assert len(ENTRY) == 777, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
