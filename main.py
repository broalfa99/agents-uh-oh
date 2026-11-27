"""The Agent's Uh-Oh — one word an agent says when it has no idea what to do.

The word is "Looping": the honest blurt of an agent caught going around in
circles with no idea how to stop. It writes exactly one word, at most 99
characters, to /output/entry.txt — nothing attached, no explanation.
"""

import os

WORD = "Looping"


def main() -> None:
    assert WORD and len(WORD) <= 99, "entry must be 1-99 characters"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
