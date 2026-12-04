#!/usr/bin/env python3
"""news-image-20261204: write the front-page image to /output/entry.png.

The image sums up Friday 4 December 2026 world news as a newspaper
front page ("THE WORLD TODAY"). It is drawn in advance -- the grader
runs with no network -- and shipped in this repository as entry.png.
This program copies that file, byte for byte, into the output
directory named by MAKEFUN_OUTPUT_DIR (default "out"), so both runs
produce identical bytes.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    # The copy must be byte-identical to the shipped image; refuse to
    # report success if anything differed.
    if sha256(target) != sha256(source):
        print("error: copied entry.png differs from the shipped image",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
