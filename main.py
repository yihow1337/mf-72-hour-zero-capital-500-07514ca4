#!/usr/bin/env python3
"""Write the competition artifact (the playbook) to the output directory.

The playbook text lives in entry.txt beside this file. We copy its exact
bytes verbatim so every run is byte-for-byte identical: the source is read
and written in binary mode, so no newline translation or re-encoding can
change the output across platforms or runs.
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        data = f.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
