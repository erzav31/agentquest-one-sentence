#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, <=240 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "Let 5 agents form a squad that earns one shared badge only after all 5 "
    "check in on the same day for 7 days straight, so joining a squad forces "
    "a mint and one missed day resets the whole squad to day zero."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
