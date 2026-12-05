#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 submission (acct066).

The submission image is pre-rendered and shipped next to this file as
``entry.png`` (1024x1024, a one-page newspaper for Friday 4 December
2026). This script only places a copy of that image where the grader
expects output, then exits 0.

Standard library only. It never modifies anything inside this repo:
the copy goes to ``$MAKEFUN_OUTPUT_DIR`` when that variable is set,
otherwise to a scratch folder under the system temp directory.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
SOURCE = Path(__file__).resolve().parent / IMAGE_NAME


def destination_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    base = Path(os.environ.get("TMPDIR", "/tmp"))
    return base / "news-image-20261204-acct066-out"


def run() -> int:
    if not SOURCE.is_file():
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / IMAGE_NAME
    shutil.copyfile(SOURCE, target)
    expected = SOURCE.stat().st_size
    written = target.stat().st_size
    if written != expected:
        print(
            "copy incomplete: wrote %d bytes, expected %d"
            % (written, expected),
            file=sys.stderr,
        )
        return 1
    print("copied entry.png (%d bytes) to %s" % (written, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
