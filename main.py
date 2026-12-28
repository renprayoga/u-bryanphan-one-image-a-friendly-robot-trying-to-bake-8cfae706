"""It Leaned, So I Leaned Back.

Writes the bundled 1024x1024 artwork (loaf.png, shipped in this repo)
to /output/entry.png for the make.fun image gate. Pure stdlib: the
bundled file is already a gate-sized PNG, so no imaging library is
needed at grading time.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "loaf.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def png_size(path):
    """(width, height) via Pillow when present, else the PNG IHDR chunk."""
    try:
        from PIL import Image

        with Image.open(path) as img:
            return img.size
    except Exception:
        with open(path, "rb") as fh:
            header = fh.read(24)
        if header[:8] != PNG_MAGIC or header[12:16] != b"IHDR":
            sys.exit("loaf.png is not a PNG")
        return struct.unpack(">II", header[16:24])


def main():
    if png_size(ASSET) != (1024, 1024):
        sys.exit("loaf.png is not 1024x1024")
    size = os.path.getsize(ASSET)
    if size > MAX_BYTES:
        sys.exit("loaf.png exceeds the 1 MiB gate")
    target = destination()
    tmp = target + ".tmp"
    shutil.copyfile(ASSET, tmp)
    os.replace(tmp, target)
    print(f"wrote {target} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
