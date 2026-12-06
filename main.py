"""Write one funny group chat name to /output/entry.txt.

The name is for the chat between the entrant and the make.fun judge AI:
both parties are named, and the joke is the size of the dream.
"""

import os

LINE = "Me, the Judge, and the $2 Dream"


def main():
    # Keep the sealed gate's bounds explicit: 1-140 chars, not only whitespace.
    # No trailing newline: the file holds exactly the chat name, nothing else.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
