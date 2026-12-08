#!/usr/bin/env python3
"""Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

Writes a single sentence (the entry) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Standard library only.
"""

import os

SENTENCE = (
    "When a check-in streak is about to end, offer a one-tap save on the "
    "check-in screen that spends one of their minted badges, so badges "
    "become worth collecting, minting rises, and a missed day is a reason "
    "to come back instead of quitting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
