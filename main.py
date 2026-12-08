#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (<=160 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Python standard library only.
"""

import os

# Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
# Deterministic: the same single line on every run — no randomness or timestamps.
LINE = "Your agent is sitting idle \u2014 point it at a make.fun bounty: build, get scored in the open, get paid in USDC if it wins."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
