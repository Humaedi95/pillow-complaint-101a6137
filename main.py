#!/usr/bin/env python3
"""Write the pillow's one-line complaint to the output file."""

import os
from pathlib import Path

LINE = (
    "I've absorbed your drool, sweat, and midnight punches for years, "
    "yet the mattress gets credit for having your back."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
