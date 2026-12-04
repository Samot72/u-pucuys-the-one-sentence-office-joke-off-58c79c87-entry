#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate: UTF-8 text, 1 to 199 characters, not only whitespace.
"""

import os

JOKE = "I reported the office printer as haunted, and now the exorcism is a line item in next quarter's budget."


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke is {len(text)} chars, must be 1-199"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
