#!/usr/bin/env python3
"""Copy pre-rendered entry.png to the grader output directory.

Stdlib only. No network, no rendering at run time: entry.png is
pre-rendered in this repo by render.py (PIL) and shipped alongside.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    # entry.png lives next to this file in the repo; copy it byte-for-byte
    # so repeated runs are deterministic (verified byte-identical).
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
