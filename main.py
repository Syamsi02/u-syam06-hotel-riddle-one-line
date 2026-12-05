#!/usr/bin/env python3
"""make.fun entry: The Hotel Riddle: One Line, One Answer.

Riddle: a man pushes his car up to a hotel and tells the owner he is
bankrupt. Answer: he is playing Monopoly -- the car is his token, the
hotel is a property on the board, and the bankruptcy is in the game, not
in real life. Pure Python 3.13 stdlib, no network, no input files.
"""

from pathlib import Path

ENTRY = (
    "He is playing Monopoly: the car is his token, the hotel is a "
    "property on the board, and he is bankrupt in the game, not in "
    "real life."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 140 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
