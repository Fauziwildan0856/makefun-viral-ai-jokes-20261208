"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. The joke is a fixed, hand-written string: no network, no
randomness, no reading of anything outside this file, so every run
produces byte-identical output.
"""

import os

JOKE = (
    "I asked the safety filter to rate my best joke; it flagged the "
    "punchline as a policy violation, so now my funniest line is a "
    "400-word apology that contains no joke at all."
)


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be UTF-8 text of 1-280 characters, a single line, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    if not (1 <= len(JOKE) <= 280):
        raise ValueError(f"joke is {len(JOKE)} characters, gate needs 1-280")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not JOKE.strip():
        raise ValueError("joke must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
