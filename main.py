#!/usr/bin/env python3
"""CRUMB & SPROCKET — entry for the make.fun bounty
"One Image: A Friendly Robot Trying to Bake Bread".

Copies the shipped entry.png (1024x1024, under 1 MiB) to /output/entry.png.
No external dependencies; deterministic; exits 0 on success.
"""

import os
import shutil
import struct
import sys


def check_gate(path: str) -> None:
    """Fail loudly if the shipped picture would miss the bounty gate:
    a whole PNG, exactly 1024x1024, at most 1 MiB."""
    size = os.path.getsize(path)
    if size > 1_048_576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG with an IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_gate(source)

    # The grader reads /output/entry.png; fall back to ./output only when
    # /output cannot be created or written (e.g. a local test run).
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dest = os.path.join(out_dir, "entry.png")
            shutil.copyfile(source, dest)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
