"""The Robot Vacuum's Best Excuse.

Writes one line -- the vacuum's excuse for missing a spot -- to
/output/entry.txt. Deterministic: the same line every run. Stdlib only.
"""

import os

EXCUSE = (
    "My map says that spot is a wall. I never argue with my map "
    "\u2014 even when the wall is a sock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
