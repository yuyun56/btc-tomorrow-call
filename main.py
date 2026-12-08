#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt (falling back to a local
output directory when /output is not writable) and prints it.

The call is one to two sentences: a committed direction and price target,
the single key catalyst, and an exact invalidation level.

Gate: /output/entry.txt is UTF-8 text of 1 to 400 characters, not only
white space.

Market reference at build time (8 Dec 2026, ~17:45 WIB): BTC trades near
$47,500 after a capitulation flush to a $43,079 close on 5 Dec, a +8%
rebound close of $46,429 on 6 Dec and a $47,428 close on 7 Dec, with the
24h range topping at $48,702. The path of least resistance while price
holds above the rebound base is a squeeze through that range high.
"""

import os
import sys

ENTRY = (
    "BTC rallies to $49,800 tomorrow as forced short covering from the "
    "Dec 5 capitulation flush to $43,079 keeps squeezing bears into the "
    "thin offers above the $48,700 range high. The call is dead on a "
    "1-hour close below $46,000."
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) < 1 or len(text) > 400:
        raise ValueError(f"entry must be 1..400 characters, got {len(text)}")
    text.encode("utf-8")
    sentences = [s for s in text.replace("!", ".").split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("entry must be one or two sentences")
    if "$" not in text:
        raise ValueError("entry must name exact price levels")


def main() -> int:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
