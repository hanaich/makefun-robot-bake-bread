#!/usr/bin/env python3
"""Ship the entry image: a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf bigger than itself.

The picture (entry.png, generated with an image model from a prompt
written for this bounty) is validated and copied byte-identically to
/output/entry.png. Standard library only, so it runs in the grader
sandbox with no third-party packages.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED = (1024, 1024)


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a PNG IHDR chunk, stdlib only."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    dims = png_dimensions(data)
    if dims != EXPECTED:
        raise ValueError(f"entry.png is {dims[0]}x{dims[1]}, expected 1024x1024")

    # Default is the grader path; an optional argv[1] lets local tests
    # redirect the copy without changing the shipped behaviour.
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    shutil.copyfile(source, output)
    # Verify the copy landed byte-identically before reporting success.
    if os.path.getsize(output) != len(data):
        raise OSError(f"copy to {output} changed size; refusing to report success")
    print(f"wrote {output}: 1024x1024 PNG, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
