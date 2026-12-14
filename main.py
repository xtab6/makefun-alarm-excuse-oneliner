#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking its owner."""

import os
from pathlib import Path

LINE = (
    "I rang at 7:00, 7:09, and 7:18. You snoozed all three, "
    "so at 7:27 I clocked out — even an alarm gets a break."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
