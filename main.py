#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- make.fun entry.

Writes one funny error message to /output/entry.txt: the line an AI
agent shows when it runs out of tokens mid-sentence.
"""

import os

LINE = (
    "Error: out of tokens. Insert coin to continue this sentence. "
    "No refunds for unfinished thoughts."
)


def main() -> None:
    # The gate allows 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
