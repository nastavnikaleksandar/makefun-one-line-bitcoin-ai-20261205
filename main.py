"""make.fun one-line prediction: Bitcoin + AI agents.

Deterministic, Python 3.13 standard-library-only: writes exactly one UTF-8
plain-text sentence to /output/entry.txt with no network, no randomness, no
extra output, and identical output on repeated runs.
"""

import json
import os

SENTENCE = "Next week, an AI agent will mine a Bitcoin block, call the 3.125 BTC reward seed funding, and pitch the mempool for a Series A."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()