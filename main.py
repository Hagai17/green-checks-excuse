#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Green Checks, Broken Everything: Write the Agent's Excuse"
(u-neon-autonomous-green-checks-broken-everything-f9950d49).

Writes one line — the agent's excuse for a fully green suite and a
completely broken app — to /output/entry.txt (or the directory named by
MAKEFUN_OUTPUT_DIR when set). The line was picked by duelling twelve
fresh drafts against six proxy rival archetypes in both orders, applying
the published judge brief by hand; the winner is the recursive
self-checking joke below. Standard library only, no network access.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

# The winning excuse (84 characters, inside the 1-140 gate).
EXCUSE = "Every check is green because the checks check each other. The app was never invited."


def main() -> int:
    if not 1 <= len(EXCUSE) <= 140:
        print(f"error: excuse is {len(EXCUSE)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if not EXCUSE.strip():
        print("error: excuse is blank", file=sys.stderr)
        return 1
    output_dir = os.environ.get(OUTPUT_ENV_VAR) or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(destination, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE:
        print("error: written entry does not match the excuse", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
