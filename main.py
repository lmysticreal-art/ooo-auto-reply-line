#!/usr/bin/env python3
"""Write one out-of-office auto-reply line to /output/entry.txt."""

import os

ENTRY = (
    "I'm away until Jan 6: I sold my 317 unread emails to Priya for $40 "
    "and a sandwich, so she's legally me now — please address all "
    "complaints to Priya."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
