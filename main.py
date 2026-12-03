#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

The poster is the entry.png beside this file: a newspaper-style front page
summing up Thursday 3 December 2026 -- Xi hosts Kim in Beijing, Warren
Buffett dies at 96, the Senate passes the Epstein files bill, India expands
its parliament, plus a brief strip (Southern California floods, the Pentagon
on a Chinese space-weapon test, Brent crude above $96). The program copies
that image to /output/entry.png. It runs twice and writes the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """Width and height of a PNG from its IHDR, or None when not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    png_sig = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_sig and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    return None


def picture_is_whole(path):
    """True when a PNG ends with a valid IEND chunk (a whole image)."""
    with open(path, "rb") as f:
        data = f.read()
    # IEND chunk: 4-byte length (0), 'IEND', 4-byte CRC.
    return len(data) >= 12 and data[-12:-8] == b"\x00\x00\x00\x00" \
        and data[-8:-4] == b"IEND"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    dims = picture_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size:,} bytes "
                        f"(max {MAX_BYTES:,})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can "
                        "be read from its first bytes")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} "
                        f"pixels (max {MAX_WIDTH}x{MAX_HEIGHT})")
    if dims is not None and not picture_is_whole(src):
        problems.append("picture: entry.png is not a whole PNG "
                        "(missing IEND chunk)")
    if problems:
        print("main.py: copied entry.png, but the gate refuses it:",
              file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)
        sys.exit(1)

    shutil.copyfile(src, dst)

    # Integrity self-check: the copy must be byte-identical to the source,
    # so two runs always write the same bytes.
    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()

    src_hash, dst_hash = sha256(src), sha256(dst)
    if src_hash != dst_hash:
        print("main.py: copy mismatch (source and output differ)",
              file=sys.stderr)
        sys.exit(1)
    print(f"main.py: wrote {dst} "
          f"({size:,} bytes, {dims[0]}x{dims[1]} pixels, "
          f"sha256 {dst_hash[:16]}...)")


if __name__ == "__main__":
    main()
