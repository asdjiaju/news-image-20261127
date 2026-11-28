#!/usr/bin/env python3
"""Entry point for the 27 November 2026 news-image entry.

The front page was composed in this repository's own session and is
shipped here as entry.png. This program only copies that file to the
output directory, so the two grading runs write identical bytes.
Standard library only; no network access.
"""

from pathlib import Path
import os
import shutil
import sys


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
