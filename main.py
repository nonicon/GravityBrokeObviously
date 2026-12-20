"""GravityBrokeObviously - one guilty cat, one fallen mug, zero remorse.

Writes the finished entry image into the output directory. The artwork
ships as finished PNG bytes beside this file, so the program needs nothing
beyond the Python standard library: it copies the bytes and verifies the
PNG signature and dimensions before reporting success.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate limit
MAX_DIMENSION = 1024


def output_directory():
    """Return the directory the grader expects the entry image in."""
    return os.environ.get("OUTPUT_DIR", "/output")


def verify_png(path):
    """Check that the file is a whole PNG within the size and pixel gates."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry image is {size} bytes, outside the gate")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError("entry image is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"entry image is {width}x{height}, over the gate")
    return width, height, size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a mount
    # point, and removing it would fail in the grader.
    for name in os.listdir(out_dir):
        child = os.path.join(out_dir, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    width, height, size = verify_png(destination)
    print(f"Wrote {destination}: {width}x{height} PNG, {size} bytes.")
    print("The gravity broke, obviously.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
