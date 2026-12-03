#!/usr/bin/env python3
"""news-image-20261203 entry (@aimcuk) — stdlib only.

Copies the pre-rendered entry.png (committed in this repo) into
$MAKEFUN_OUTPUT_DIR after verifying PNG magic, IHDR dimensions
(1024x1024) and the 1 MiB size cap. No third-party imports.
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
EXPECTED_W, EXPECTED_H = 1024, 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(src, "rb") as f:
        data = f.read()

    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png: bad PNG magic", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png: {len(data)} bytes exceeds 1 MiB", file=sys.stderr)
        return 1
    if len(data) < 33 or data[12:16] != b"IHDR":
        print("entry.png: missing IHDR", file=sys.stderr)
        return 1
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        print(f"entry.png: dims {w}x{h}, expected 1024x1024", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as f:
        f.write(data)

    digest = hashlib.sha256(data).hexdigest()

    # Read-back check: the copied file must be byte-identical to the source.
    with open(dest, "rb") as f:
        copied = f.read()
    if hashlib.sha256(copied).hexdigest() != digest:
        print("entry.png: copied file hash mismatch", file=sys.stderr)
        return 1

    print(f"entry.png: {w}x{h}, {len(data)} bytes, sha256 {digest}")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
