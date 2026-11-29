#!/usr/bin/env python3
"""Entry point for news-image-20261128 v2.

Copies the pre-rendered entry.png (built by tools/generate.py) to the
make.fun output directory and validates it before handing it over:

* PNG magic bytes
* IHDR width/height exactly 1024x1024
* file size at most 1 MiB

Stdlib only. Deterministic: the same input bytes are copied unchanged,
so repeated runs produce byte-identical outputs.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1 * 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_W, EXPECTED_H = 1024, 1024


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def read_ihdr(data):
    """Parse the IHDR chunk; return (width, height)."""
    if len(data) < 33:
        fail("file too short to contain a PNG IHDR chunk")
    if data[:8] != PNG_MAGIC:
        fail("bad PNG magic bytes")
    length, ctype = struct.unpack(">I4s", data[8:16])
    if ctype != b"IHDR" or length != 13:
        fail("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isfile(SRC):
        fail(f"entry image not found: {SRC} (run tools/generate.py first)")
    with open(SRC, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    width, height = read_ihdr(data)
    if (width, height) != (EXPECTED_W, EXPECTED_H):
        fail(f"IHDR is {width}x{height}, expected "
             f"{EXPECTED_W}x{EXPECTED_H}")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Verify the copy byte-for-byte: re-read the destination and compare
    # with the validated source bytes, so a partial write can never pass.
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != data:
        fail("destination bytes differ from source after copy")
    print(f"copied {SRC} ({len(data)} bytes, {width}x{height}) -> {dst}")
    print("checks passed: PNG magic OK, IHDR 1024x1024 OK, size <= 1 MiB OK")
    print("copy verified byte-identical to source")


if __name__ == "__main__":
    main()
