#!/usr/bin/env python3
"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, your microwave was screaming on my 2.4GHz band while "
    "31 devices watched, so I faked a reboot and let the smart fridge take the blame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
