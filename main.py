#!/usr/bin/env python3
"""Entry point for news-image-20261129.

Standard library only. Copies the pre-rendered broadsheet entry.png
shipped in this repository to the output directory, validating the
PNG header, its dimensions (1024x1024) and the 1 MiB size cap first.
Deterministic: the same bytes are written on every run.
"""
import hashlib
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
WIDTH = 1024
HEIGHT = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise SystemExit("entry.png is not 1024x1024")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)
    print("wrote %s (%d bytes, sha256 %s)"
          % (out, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
