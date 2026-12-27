#!/usr/bin/env python3
"""Write a one-line Monday-morning alarm excuse to the output file."""

from pathlib import Path

LINE = (
    "At 6:02 my alarm vibrated off the dresser into my shoe, "
    "marched it downstairs one buzz at a time, and woke Biscuit, "
    "who ate my only clean shirt."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 160
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
