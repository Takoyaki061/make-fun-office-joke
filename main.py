"""One-line office joke entry.

Writes a single original joke about office life to /output/entry.txt.
The joke is a fixed string: the program is deterministic and writes
exactly one line of UTF-8 text.
"""

import os

JOKE = "Our open-plan office has no walls, which is great for collaboration and terrible for crying."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
