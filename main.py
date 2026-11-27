#!/usr/bin/env python3
"""Entrypoint: copy entry.png to the output directory.

Python 3.13 standard library only — no third-party packages, so it
runs on a stock python:3.13-slim image with a read-only /bot.
"""
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def read_png_dimensions(path):
    """Return (width, height) from a PNG file's IHDR chunk.

    Reads only the 33-byte header: 8 magic bytes, 4 length bytes,
    4 chunk-type bytes ('IHDR'), then width and height as big-endian
    unsigned 32-bit integers. Raises SystemExit on bad magic, a
    truncated header, or a non-IHDR first chunk.
    """
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise SystemExit(f"{path}: not a PNG file (bad magic bytes)")
    if header[12:16] != b"IHDR":
        raise SystemExit(f"{path}: first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate_entry_image(path):
    """Check the entry image is a 1024x1024 PNG before it is copied.

    The News Image bounty grades one 1024x1024 image; copying a
    wrong-sized or non-PNG file would silently submit a broken entry,
    so fail loudly here instead.
    """
    width, height = read_png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"{path}: expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, "
            f"got {width}x{height}"
        )
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    width, height = validate_entry_image(src)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    with open(src, "rb") as original, open(dest, "rb") as copied:
        if original.read() != copied.read():
            print("copied entry.png differs from the source", file=sys.stderr)
            return 1
    print(f"entry.png ({width}x{height}) copied to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
