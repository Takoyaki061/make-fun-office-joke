"""One-line office joke entry.

Writes a single original joke about office life to /output/entry.txt.
The joke is a fixed string: the program is deterministic and writes
exactly one line of UTF-8 text.

The joke is checked against the competition gate before it is written:
UTF-8 text, 1 to 200 characters, a single line, not only whitespace.
"""

import os

JOKE = "Our open-plan office has no walls, which is great for collaboration and terrible for crying."

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the joke unchanged, or fail loudly if it breaks the gate."""
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> None:
    joke = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(joke + "\n")


if __name__ == "__main__":
    main()
