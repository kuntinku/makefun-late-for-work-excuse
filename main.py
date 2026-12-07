#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the excuse for
being late to work. The line is spoken at the office door: the smart
fridge held breakfast hostage until its updated terms of service were
accepted — fresh, specific, and one absurd step further than traffic
or an alarm clock.
"""

import os

ENTRY = (
    "Sorry I'm late - my smart fridge held breakfast hostage until I "
    "accepted its updated terms of service."
)

# The competition gates entry.txt at 1-120 characters (line + newline).
MAX_CHARS = 120


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
