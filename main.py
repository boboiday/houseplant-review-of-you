#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes exactly one line of text -- the plant's own performance review
of its human caretaker -- to /output/entry.txt and prints it.
Deterministic, stdlib only, no network, no randomness.
"""

import os
from pathlib import Path

# The plant's verdict on its caretaker.
# One line, one verdict: the plant has spoken, and the pot is the witness.
LINE = "He waters me every Sunday, whether I'm thirsty or drowning."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
