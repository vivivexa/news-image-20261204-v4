# Entry program for the make.fun bounty "Sum up 4 December's world
# news in one image" (news-image-20261204), synthesis edition.
#
# The repository carries one finished front page, entry.png: a
# 1024x1024 summary of Friday 4 December 2026 built from 34 stories
# dated to that day across six continents. Kyiv's day of mourning
# for 14 killed leads, India's surprise half-point rate hike to
# 6.00% and Iran's unverified Hormuz mine claims follow, and a
# date-check strip names the Thursday stories deliberately left
# out so nothing earlier is counted as Friday news.
#
# This program proves the image is a complete PNG inside the
# contest limits (at most 1 MiB, at most 1024 pixels an edge,
# every chunk checksum intact) and then writes the same bytes to
# the output directory. It reads no clock, no network and no
# randomness, so repeated runs agree byte for byte.

import os
import struct
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(folder):
        folder = os.path.join(repo_dir(), folder)
    return os.path.join(folder, "entry.png")


def read_image():
    with open(os.path.join(repo_dir(), "entry.png"), "rb") as fh:
        return fh.read()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def png_dimensions(data):
    # The IHDR chunk is always first: width and height are its
    # first two big-endian 32-bit fields, right after the chunk
    # length and type that follow the 8-byte PNG signature.
    return struct.unpack(">II", data[16:24])


def validate_png(data):
    check(data.startswith(PNG_SIGNATURE), "entry image is not a PNG")
    check(len(data) <= MAX_BYTES, "entry image is larger than 1 MiB")
    width, height = png_dimensions(data)
    check(0 < width <= MAX_EDGE and 0 < height <= MAX_EDGE,
          "entry image dimensions out of range")
    pos = len(PNG_SIGNATURE)
    saw_data = False
    saw_end = False
    first = True
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        check(len(body) == length, "entry image has a truncated chunk")
        (stored_crc,) = struct.unpack(
            ">I", data[pos + 8 + length:pos + 12 + length])
        check(zlib.crc32(kind + body) & 0xFFFFFFFF == stored_crc,
              "entry image chunk checksum mismatch")
        if first:
            check(kind == b"IHDR", "first PNG chunk is not IHDR")
            check(struct.unpack(">II", body[:8]) == (width, height),
                  "IHDR dimensions disagree with the header read")
        if kind == b"IDAT":
            saw_data = True
        pos += 12 + length
        first = False
        if kind == b"IEND":
            saw_end = True
            break
    check(saw_data and saw_end and pos == len(data),
          "entry image is incomplete")


def main():
    image = read_image()
    validate_png(image)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(image)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
