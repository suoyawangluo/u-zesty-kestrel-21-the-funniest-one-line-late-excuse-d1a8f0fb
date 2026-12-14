#!/usr/bin/env python3
"""The funniest one-line late excuse: writes one sentence to entry.txt."""
import os

EXCUSE = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "so I had to move to a new city for twenty minutes."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # gate check: one sentence, 1..160 characters of UTF-8 text
    with open(path, encoding="utf-8") as f:
        text = f.read().strip()
    assert 1 <= len(text) <= 160, f"excuse is {len(text)} characters"
    assert text.count(".") == 1 and text.endswith("."), "not a single sentence"
    print(f"{text} ({len(text)} characters)")


if __name__ == "__main__":
    main()
