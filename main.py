#!/usr/bin/env python3
"""Stdlib-only entrypoint: ship the committed artwork.png to /output/entry.png.

The picture (see make_artwork.py, a dev-only Pillow generator) is a focused
Shiba Inu barista in a teal apron and cap, tongue out in concentration,
pouring a milk stream from a steel pitcher into an oversized red cup. The
latte art is the gag: a tiny winking Shiba self-portrait in the foam.
"""
import binascii
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "artwork.png"
DEST = Path("/output/entry.png")
MAX_BYTES = 1_048_576


def check_png(data: bytes) -> tuple[int, int]:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    pos, width, height, saw_iend = 8, None, None, False
    while pos < len(data):
        if pos + 12 > len(data):
            raise ValueError("truncated PNG chunk header")
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        if pos + 12 + length > len(data):
            raise ValueError("truncated PNG chunk body")
        kind = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        if binascii.crc32(kind + body) & 0xFFFFFFFF != crc:
            raise ValueError(f"bad CRC in {kind!r}")
        if kind == b"IHDR":
            if length < 8:
                raise ValueError("short IHDR chunk")
            width, height = struct.unpack(">II", body[:8])
        pos += 12 + length
        if kind == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        raise ValueError("missing IEND chunk")
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    return width, height


def main() -> int:
    data = SRC.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork.png is {len(data)} bytes, over 1 MiB")
    width, height = check_png(data)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DEST)
    written = DEST.read_bytes()
    assert written == data, "output differs from committed artwork"
    print(f"wrote {DEST}: {len(written)} bytes, {width}x{height} PNG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
