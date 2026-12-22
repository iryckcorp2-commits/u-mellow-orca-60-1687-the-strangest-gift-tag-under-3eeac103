"""The Strangest Gift Tag Under the Christmas Tree.

Writes the gift tag to /output/entry.txt.
"""

import os

ENTRY = (
    "To: Mark. From: your left sock. I did not vanish in the laundry. "
    "I left. This replacement has my blessing."
)


def main():
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
