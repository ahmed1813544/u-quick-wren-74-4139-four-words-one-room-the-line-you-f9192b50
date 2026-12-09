"""Entry for make.fun bounty
u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50
"Four Words, One Room: The Line You Said Out Loud"

Writes one line (at most 140 characters) to /output/entry.txt:
a sentence actually said out loud to a room full of people and
immediately regretted, quoted as speech, with one sentence of
context before it.
"""

import os

ENTRY = (
    "At the leaving-do, three drinks in, I raised my glass to the boss. "
    '"To the man who made this place hell \u2014 I mean, home. Home! Cheers."'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
