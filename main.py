"""Fortune in One Breath.

Writes one single-sentence fortune for a person living in 2026 to
/output/entry.txt: a paper-slip line about screens, speed and
uncertainty that still reads true a week later.
"""

import os

MESSAGE = (
    "Put the phone down: the life you're scrolling past "
    "is the one you're living."
)
# 76 characters, one sentence: a direct command that turns into counsel,
# with the reversal (scrolling past life / living it) as the memorable turn.


def main() -> None:
    text = MESSAGE.strip()
    assert 1 <= len(text) <= 80, f"entry is {len(text)} chars, gate needs 1-80"
    assert text.count(".") <= 1, "entry must be a single sentence"
    assert text, "entry must not be blank"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == text, "round-trip mismatch"
    assert 1 <= len(written) <= 80


if __name__ == "__main__":
    main()
