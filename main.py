#!/usr/bin/env python3
"""SOL Tomorrow entry: writes one sharp one-line SOL/USD call for Dec 10.

The call is a fixed, deterministic string: an exact price level, the day,
and the single catalyst behind it. No network, no randomness, no input.
"""

import os

CALL = (
    "SOL closes Dec 10 at $66.80 as the epoch-boundary unstake unlock "
    "frees 2.1M SOL and validators dump it into thin pre-holiday books."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry length {len(text)} out of 1-160 range")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
