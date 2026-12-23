#!/usr/bin/env python3
"""Paws Up, Halo On: a cat, a fallen mug, and overwhelming evidence.

The entry picture ships beside this file as entry.png: a chubby
grey-and-white tuxedo cat sits upright on a sunlit kitchen table with
both front paws raised in surrender, a crooked halo over its head and
huge innocent eyes glancing away. Beside it a teal mug lies on its
side in a glossy coffee spill, wet paw prints trail from the puddle
straight to the cat, and one raised paw is still dripping coffee.

Running this program writes that picture to /output/entry.png, the
single square image the grader reads. It uses only the standard
library, reads nothing from the network, and is deterministic: every
run produces exactly the same bytes.
"""

import os
import shutil
import sys

TITLE = "Paws Up, Halo On"
PICTURE_NAME = "entry.png"
OUTPUT_DIR = "/output"
MAX_BYTES = 1024 * 1024


def picture_path():
    """Return the path of the shipped picture, beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, PICTURE_NAME)


def check_picture(path):
    """Refuse to ship anything but a whole, in-cap PNG."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width != height or width > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, not square <=1024")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    return width, size


def main(argv):
    """Write the picture to /output/entry.png (or argv[1] if given)."""
    source = picture_path()
    width, size = check_picture(source)
    target = argv[1] if len(argv) > 1 else os.path.join(OUTPUT_DIR, PICTURE_NAME)
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    shutil.copyfile(source, target)
    print(f"{TITLE}: wrote {target} ({width}x{width}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
