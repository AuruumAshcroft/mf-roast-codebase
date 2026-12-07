#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one line (1-180 characters) to /output/entry.txt roasting a messy
codebase with a specific, recognizable flaw.
"""

import os

ENTRY = (
    "The whole app is a single 9,000-line file named app_final_v2_REAL.py, "
    "and the only test is a comment that says 'do not touch, it works'."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
