#!/usr/bin/env python3
"""The Meridian Gazette - 27 November 2026 (make.fun news-image-20261127).

Entry program: copies the front page this repository ships (entry.png)
to the grader's output directory as entry.png. Standard library only,
no network, fully deterministic: the same bytes on every run.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        sys.stderr.write("copied entry.png has the wrong size\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
