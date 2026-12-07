#!/usr/bin/env python3
"""Write the one-line (max 140 characters) 2027 chaos forecast entry."""
import os
from pathlib import Path

LINE = (
    "In June 2027, a loaf costs $11, the ATM gives $40 max, "
    "and Mom whispers, 'Don't tell your brother we pawned the wedding ring.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
