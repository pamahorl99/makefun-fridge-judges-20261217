#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os

LINE = (
    "2 a.m., fourth opening: nothing respawned, the pickles aren't talking, "
    "and I'm just a cold TV you're watching barefoot, "
    "eating shredded cheese by the handful."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
