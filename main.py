#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest sentence to /output/entry.txt.
Pure standard library only; deterministic output.

Revision: the first draft ended "...ruder than drowning in it."
"drowning quietly" lands harder — it names the cost (silence) instead
of restating the inbox, and it is one word shorter.
"""

import os

SENTENCE = (
    "Your inbox isn't overflowing because you're important; "
    "it's overflowing because saying no feels ruder than drowning quietly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
