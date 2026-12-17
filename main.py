#!/usr/bin/env python3
"""CRUMB & SPROCKET — entry for the make.fun bounty
"One Image: A Friendly Robot Trying to Bake Bread".

Copies the shipped entry.png (1024x1024, under 1 MiB) to /output/entry.png.
No external dependencies; deterministic; exits 0 on success.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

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
