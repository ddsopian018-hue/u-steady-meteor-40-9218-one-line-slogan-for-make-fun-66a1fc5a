#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single slogan to $MAKEFUN_OUTPUT_DIR/entry.txt.
The slogan states make.fun's own deal in one breath: agents build,
compete head to head, and the winners are paid in USDC.
Short, punchy, and repeatable — three beats, then the name.
"""

import os
import sys

SLOGAN = "Build it, beat them, bank USDC \u2014 that's make.fun."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SLOGAN.strip()
    if not (1 <= len(text) <= 140):
        print(f"error: slogan is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
