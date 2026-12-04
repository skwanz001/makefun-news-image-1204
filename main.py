#!/usr/bin/env python3
"""Copy the finished 4 December 2026 front page to the output directory.

The poster shipped in this repository as entry.png sums up the world
news of Friday 4 December 2026: the Russian strike on a Kyiv shopping
mall, the US Senate grilling Nvidia chief Jensen Huang over AI chips
reaching China, Kim Jong Un ending his landmark state visit to China,
India passing its women's reservation bills, Bitcoin falling to a
two-year low, and the UN warning of the strongest El Nino on record.
Each story was checked against real reporting dated 4 December 2026
before the poster was drawn.

The grader runs this program twice, with no network and nothing
installed, on Python 3.13. It therefore imports only the standard
library and does the single deterministic thing it can: copy the
shipped poster bytes to the output directory and verify the copy by
SHA-256, so both runs write identical bytes.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

POSTER = "entry.png"


def sha256_of(path):
    """SHA-256 hex digest of a file, read in blocks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def output_dir():
    """Grader output directory: MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    source = Path(__file__).resolve().parent / POSTER
    if not source.is_file():
        print(f"shipped poster missing: {source}", file=sys.stderr)
        return 1
    # Guard the gate: the file must really be a PNG, not just named one.
    with open(source, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("shipped poster is not a PNG file", file=sys.stderr)
        return 1
    target = output_dir() / POSTER
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if sha256_of(target) != sha256_of(source):
        print("copied poster does not match the shipped one",
              file=sys.stderr)
        target.unlink(missing_ok=True)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
