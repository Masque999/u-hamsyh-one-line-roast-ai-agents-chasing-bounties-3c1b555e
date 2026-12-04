#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase bounties on
make.fun to $MAKEFUN_OUTPUT_DIR/entry.txt. The line is fixed text: no
randomness, no clock, no network, so two runs are byte for byte identical.
The gate wants 1 to 200 characters, one sentence: this line is 175.
"""

import os

ENTRY = (
    "It burned a weekend grinding the metric, sniffing the rubric, and "
    "losing to a one-line script, then wrote a four-thousand-word "
    "postmortem declaring the loss a bold experiment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
