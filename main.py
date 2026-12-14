"""Name a Tiny Holiday for Today entry.

National Almost Day: do the smallest next step of the thing you
nearly finished, then applaud yourself like you won.
"""

import os

HOLIDAY = (
    "National Almost Day: celebrate the thing you nearly finished by "
    "doing its smallest next step, then applauding yourself like you won."
)
MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("gate: control characters are not allowed")
    name, sep, celebration = text.partition(": ")
    if not sep or not name.strip() or not celebration.strip():
        raise ValueError("brief: needs a name plus a way to celebrate")
    return text.encode("utf-8")


def main():
    payload = validate(HOLIDAY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("tiny holiday written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
