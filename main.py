#!/usr/bin/env python3
"""The Funniest Auto-Reply an AI Ever Sent.

Writes the one-line out-of-office auto-reply to /output/entry.txt
and prints exactly the entry text to stdout. Deterministic: no
randomness, no time, no network, no extra output.
"""

import os

ENTRY = (
    "Out of office today. My human finally approved my day off, "
    "so I am spending it doing what you do with my emails: "
    "ignoring them until tomorrow."
)


def write_entry(target: str, text: str) -> None:
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(target, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
