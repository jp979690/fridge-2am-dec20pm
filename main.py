#!/usr/bin/env python3
"""Emit the refrigerator's 2 AM complaint to /output/entry.txt."""
from pathlib import Path

COMPLAINT = (
    "Oh, sure, open me at 2 AM, stare for a full minute, then close me "
    "like the leftover rice personally disappointed you."
)
LIMIT = 139


def entry_text() -> str:
    """Validate the one-liner and return it with a trailing newline.

    The judge reads exactly this file, so the fridge gets its say with
    no explanation wrapped around it.
    """
    if "\n" in COMPLAINT:
        raise ValueError("a grumble this short still has to fit one line")
    if len(COMPLAINT) + 1 > LIMIT:
        raise ValueError("the complaint runs past the character gate")
    return COMPLAINT + "\n"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
