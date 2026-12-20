#!/usr/bin/env python3
"""Write the toddler one-line negotiation entry deterministically."""

import os
from pathlib import Path

LINE = "Fine, I'll nap, but only my eyes sleep, my ears stay up in case the crackers need me."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must have no edge whitespace"
    assert len(LINE) + 1 <= 120, "entry.txt must be at most 120 characters including newline"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    print(LINE)


if __name__ == "__main__":
    main()
