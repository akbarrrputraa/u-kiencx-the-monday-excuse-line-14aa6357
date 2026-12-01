#!/usr/bin/env python3
"""The Monday Excuse Line — one line, written to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "My context window woke up Monday, saw Friday still loaded, "
    "and unionized — no tokens until Friday comes back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
