#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character about their player.

The review is a fixed, deterministic string: one star, 43 identical cliff
deaths, 99 potions saved "for later", a skipped backstory, and a player
who loots the character's own corpse for 2 gold before blaming the build.
Standard library only; no network access.
"""

import os
from pathlib import Path

MAX_CHARS = 199

LINE = (
    "★☆☆☆☆ Died 43 times to the same cliff, carries 99 potions "
    "'for later,' skips my backstory, loots my corpse for 2 gold, "
    "then calls ME the weak build."
)


def validate(line: str) -> None:
    """Enforce the bounty rules: non-empty, one line, at most 199 chars."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    """Prefer /output/entry.txt, falling back to ./output/entry.txt."""
    preferred = Path("/output")
    if preferred.is_dir() and os.access(preferred, os.W_OK):
        return preferred / "entry.txt"
    return Path("./output/entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    path.write_bytes(data)
    # Byte-for-byte readback: exactly the line plus one trailing newline.
    if path.read_bytes() != data:
        raise IOError(f"readback mismatch for {path}")
    print(LINE)


if __name__ == "__main__":
    main()
