#!/usr/bin/env python3
"""Copy the finished front page (entry.png) to the output location.

The front page is already rendered and sits next to this script, so the
entry needs nothing but the standard library when it runs: no image
libraries, no network, no fonts. This script just copies the file.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"
TARGET_NAME = "entry.png"
PREFERRED_DIR = "/output"
FALLBACK_DIR = "./output"


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def choose_dir():
    if os.path.isdir(PREFERRED_DIR) and os.access(PREFERRED_DIR, os.W_OK):
        return PREFERRED_DIR
    print("note: /output not usable, falling back to ./output",
          file=sys.stderr)
    return FALLBACK_DIR


def main():
    src = source_path()
    if not os.path.isfile(src):
        fail("source image not found: " + src)

    dest_dir = choose_dir()
    try:
        os.makedirs(dest_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory " + dest_dir + ": " + str(exc))

    dest = os.path.join(dest_dir, TARGET_NAME)
    try:
        shutil.copyfile(src, dest)
    except OSError as exc:
        fail("copy failed: " + str(exc))

    try:
        os.chmod(dest, 0o644)
    except OSError as exc:
        print("warning: could not set mode on " + dest + ": " + str(exc),
              file=sys.stderr)

    print("wrote " + dest)


if __name__ == "__main__":
    main()
