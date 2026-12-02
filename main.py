#!/usr/bin/env python3
"""Release Notes From Real Life - round 3 entry.

Writes one brutally honest changelog line to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = (
    "v2.9.1: Password reset #9 this month. Answered the security question, "
    "entered the verification code, chose a new password. "
    "It was the old password."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
