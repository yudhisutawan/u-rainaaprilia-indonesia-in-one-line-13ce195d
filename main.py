"""Indonesia in One Line — make.fun entry.

Writes a single 163-character line promoting Indonesia to /output/entry.txt.
Stdlib only; writes nothing into the repository directory.
"""

import os

ENTRY = (
    "Swim beside a whale shark the size of a bus in Cenderawasih Bay, "
    "then eat sago porridge with the fishermen who found it for you "
    "\u2014 Jakarta flights start under $100."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    # One line only: the gate rejects anything but a single line of text,
    # so refuse embedded newlines rather than silently writing them.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
