#!/usr/bin/env python3
"""Deliver the acct066 newspaper image for news-image-20261204.

The artwork itself lives beside this script as ``entry.png``: a
1024 by 1024 front page that sums up Friday 4 December 2026 in
forty-two stories. Nothing here draws or edits that artwork. The
job of this script is narrower: stream an exact copy of the file
into the directory the grader nominated, confirm the copy byte for
byte, and report success.

Only the Python standard library is used. The repository is left
untouched; output lands in ``$MAKEFUN_OUTPUT_DIR`` when the grader
sets it, and in a scratch directory under the system temporary
area otherwise.
"""

import hashlib
import os
import sys
from pathlib import Path

ARTWORK = "entry.png"
CHUNK = 1024 * 256


def artwork_path() -> Path:
    """Absolute path of the image shipped with this entry."""
    return Path(__file__).resolve().with_name(ARTWORK)


def output_root() -> Path:
    """Where the grader wants the finished image."""
    nominated = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if nominated:
        return Path(nominated)
    scratch = Path(os.environ.get("TMPDIR", "/tmp"))
    return scratch / "news-image-20261204-acct066-delivery"


def digest_of(path: Path) -> str:
    """Hex SHA-256 of a file, read in chunks."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def deliver(source: Path, target_dir: Path) -> Path:
    """Copy ``source`` into ``target_dir`` and verify the result."""
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / ARTWORK
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            block = reader.read(CHUNK)
            if not block:
                break
            writer.write(block)
    if digest_of(target) != digest_of(source):
        raise ValueError("delivered copy does not match the source image")
    if target.stat().st_size != source.stat().st_size:
        raise ValueError("delivered copy has the wrong size")
    return target


def main(argv=None) -> int:
    """Entry point: copy the artwork out and confirm it."""
    del argv
    source = artwork_path()
    if not source.exists():
        print("artwork %s not found next to this script" % ARTWORK,
              file=sys.stderr)
        return 1
    try:
        target = deliver(source, output_root())
    except (OSError, ValueError) as problem:
        print("delivery failed: %s" % problem, file=sys.stderr)
        return 1
    print("delivered %s (%d bytes) to %s"
          % (ARTWORK, target.stat().st_size, target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
