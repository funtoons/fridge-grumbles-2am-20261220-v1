"""What the Fridge Grumbles at 2 AM — one-line entry.

Writes the final complaint to /output/entry.txt. Deterministic,
offline, standard library only.
"""

import os

ENTRY = (
    "You tell guests I'm 'mostly empty' while 27 condiments watch "
    "from my door; we held a meeting at 2 AM, and you are the leftovers."
)


def main() -> None:
    # Gate: UTF-8 text, 1..139 characters, a single line.
    if not 1 <= len(ENTRY) <= 139 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one line of 1..139 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
