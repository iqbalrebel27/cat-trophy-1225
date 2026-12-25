"""The Trophy Raising — wordless proud cat at an obvious crime scene.

Copies the bundled entry.jpg to entry.png in the output directory.
Standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
        os.getcwd(),
        here,
    ]
    for dest_dir in candidates:
        if not dest_dir:
            continue
        try:
            os.makedirs(dest_dir, exist_ok=True)
            shutil.copyfile(src, os.path.join(dest_dir, "entry.png"))
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    sys.exit(main())
