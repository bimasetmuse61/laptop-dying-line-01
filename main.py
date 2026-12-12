#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 chars) to /output/entry.txt: the laptop's dying
last words, in its own sarcastic voice — a confession it could only make
at 1% battery, aimed at the 47 tabs that drained it.
"""

import os

LINE = "At 1%, I can finally say it: I never liked your 47 open tabs."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
