#!/usr/bin/env python3
"""Entry point for news-image-20261129 (stdlib only).

Copies the repository's entry.png to <MAKEFUN_OUTPUT_DIR or '/output'>/entry.png
and enforces the judge gate: PNG magic, size <= 1 MiB, dimensions 1..1024.
Runs identically in the grader's python:3.13-slim image (no Pillow, no fonts).
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png: bad PNG magic", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", head[16:24])
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png: {size} bytes exceeds 1 MiB", file=sys.stderr)
        return 1
    if not (1 <= width <= MAX_DIM and 1 <= height <= MAX_DIM):
        print(f"entry.png: {width}x{height} outside 1..1024 gate",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"entry.png OK: {size} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
