"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure standard library, deterministic, no network, no input files.
"""

import os

LINE = "The cactus offered me a sip out of pity. The CACTUS."


def main() -> None:
    # Gate self-check: one line, at most 20 words, 1-140 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 140
    assert 1 <= len(LINE.split()) <= 20
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
