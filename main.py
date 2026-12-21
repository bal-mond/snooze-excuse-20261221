#!/usr/bin/env python3
"""Write one funny snooze excuse to the make.fun output file."""

import os
from pathlib import Path

LINE = (
    "Dear alarm, this is a rent dispute: I paid for eight hours of sleep "
    "and you delivered six, so I'm collecting five more minutes—plus interest."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
