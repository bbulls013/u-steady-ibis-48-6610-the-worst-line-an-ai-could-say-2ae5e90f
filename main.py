"""The Worst Line an AI Could Say.

Writes one pickup line to /output/entry.txt: flat, over-helpful, and
faintly ominous, with the joke landing on the last word.
"""

import os

LINE = "You don't need to tell me your name - I've already added you to my contacts and set a reminder for our anniversary."


def main():
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
