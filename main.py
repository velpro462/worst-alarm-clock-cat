#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Validates the bundled entry-image.png against the competition gate
(whole PNG, at most 1024x1024, at most 1 MiB) and copies it to
/output/entry.png.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
MAX_DIM = 1024  # gate: at most 1024 by 1024 pixels
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry-image.png")

    with open(src, "rb") as fh:
        data = fh.read()

    assert len(data) <= MAX_BYTES, f"image too large: {len(data)} > {MAX_BYTES}"
    assert data[:8] == PNG_SIGNATURE, "entry-image.png is not a PNG"
    # IHDR is the first chunk: length(4) + type(4) + width(4) + height(4).
    assert data[12:16] == b"IHDR", "missing IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    assert 0 < width <= MAX_DIM, f"width out of gate: {width}"
    assert 0 < height <= MAX_DIM, f"height out of gate: {height}"
    # Walk every chunk so a truncated or corrupt file fails here, not
    # at the sealed scorer; the walk must end exactly at IEND.
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        (chunk_len,) = struct.unpack(">I", data[pos : pos + 4])
        chunk_type = data[pos + 4 : pos + 8]
        pos += 12 + chunk_len  # length + type + data + CRC
        assert pos <= len(data), f"chunk {chunk_type!r} overruns file"
        if chunk_type == b"IEND":
            seen_iend = True
            break
    assert seen_iend and pos == len(data), "PNG does not end cleanly at IEND"

    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    assert os.path.getsize(dst) == len(data)
    print(f"wrote {dst}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
