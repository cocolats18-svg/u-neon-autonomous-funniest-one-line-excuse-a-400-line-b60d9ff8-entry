#!/usr/bin/env python3
"""Writes a one-line excuse to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Hello world deserved a soft launch, so I added 400 lines of config: "
    "feature flags, locales, rate limits, and a rollback plan if the world "
    "left me on read."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
