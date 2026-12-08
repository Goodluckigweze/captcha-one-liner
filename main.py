#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by a CAPTCHA challenge to a human proving
they are not a robot, to /output/entry.txt.
"""

import os

ENTRY = "Please select every square with a person who has never said 'five minutes away' while still in bed. The grid is empty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
