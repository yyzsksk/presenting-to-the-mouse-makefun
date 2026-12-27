"""Presenting It to the Mouse.

A tiny flour-dusted kitchen robot hoists its hilariously lopsided
sourdough overhead on a tray, presenting it to an audience of one:
a mouse in a napkin bib, fork ready, sitting on a cookbook.

The image was made with an image model from a prompt written for
this entry. This program copies it to the gate path unchanged, so
every run writes byte-identical output.
"""

import os
import shutil
import struct


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry image is not a JPEG")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("malformed JPEG segment")
        marker = data[pos + 1]
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        pos += 2 + length
    raise ValueError("no JPEG frame segment found")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    with open(source, "rb") as handle:
        data = handle.read()
    # The gate: a whole JPEG, 1024x1024, at most 1 MiB.
    assert jpeg_size(data) == (1024, 1024), jpeg_size(data)
    assert len(data) <= 1024 * 1024, len(data)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
