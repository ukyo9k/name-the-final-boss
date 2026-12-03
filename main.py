"""Name the Final Boss — make.fun entry.

Writes one original final boss name to /output/entry.txt.
Standard library only; no network, no reads outside this file.
"""

import os

BOSS_NAME = "The Godgrave"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
