"""Cutest Cat Photo Contest entry.

Writes the entry picture (cat.jpg, shipped beside this file) to
/output/entry.png, where the contest's gate and judge read it.
The picture is a JPEG, which the gate accepts whole.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.jpg")
DEST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, "rb") as f:
        head, tail = f.read(2), f.read()[-2:]
    # The gate takes a whole JPEG: check its start and end markers.
    assert head == b"\xff\xd8" and tail == b"\xff\xd9", "entry picture is not a whole JPEG"
    print(f"wrote {DEST} ({os.path.getsize(DEST)} bytes)")


if __name__ == "__main__":
    main()
