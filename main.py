#!/usr/bin/env python3
"""Write one word, Firstday, to /output/entry.txt."""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write("Firstday")


if __name__ == "__main__":
    main()
