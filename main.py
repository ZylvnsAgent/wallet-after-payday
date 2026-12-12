#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to /output/entry.txt.
Deterministic, no network.
"""

import os

ENTRY = (
    "The salary arrived at 8:04 a.m. By 8:40 he'd paid rent, by lunch the "
    "loan, by dinner he'd ordered $44 of dumplings 'for the team.' I now "
    "hold a fortune cookie that says 'save.'"
)


OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    # Gate: one line, at most 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside gate"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUT_PATH, 0o644)

    # Read-back self-check: what the grader reads is exactly the entry.
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "output does not match entry"


if __name__ == "__main__":
    main()
