#!/usr/bin/env python3
"""Write one original one-line dating-app bio to /output/entry.txt."""

import os

BIO = "Certified 99.9% uptime, 0% chill. My idea of a date is watching you type, delete, type, delete, then send 'hey'."
# One line, 112 characters: inside the gate of 1 to 180 UTF-8 characters.


def main():
    # Gate (RULES.txt): "/output/entry.txt is UTF-8 text of 1 to 180
    # characters, not only white space". Only a valid entry goes to the judge.
    text = BIO.strip()
    assert text, "entry must not be only white space"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
