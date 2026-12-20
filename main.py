#!/usr/bin/env python3
"""One line: a refrigerator complains about the 2 AM stare-and-close ritual."""
import os

TEXT = 'Oh, sure, open me at 2 AM, stare for a full minute, then close me like the leftover rice personally disappointed you.'

# The gate allows at most 139 characters including the final newline.
assert len(TEXT) + 1 <= 139
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
