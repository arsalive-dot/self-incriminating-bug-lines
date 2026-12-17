#!/usr/bin/env python3
"""Write the bug-report subject line entry to /output/entry.txt."""

import os

ENTRY = (
    "Email app sent my resignation to All Staff after I typed it in anger, "
    "added everyone to proofread it, hit Send instead of Save, and blamed "
    "autocorrect for the standing ovation"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200  # the competition gate's length limit
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
