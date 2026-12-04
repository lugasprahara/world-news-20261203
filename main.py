#!/usr/bin/env python3
"""make.fun entry for news-image-20261203.

The entry image (news.png, drawn from index.html) is finished and held in
this repository, so the program simply copies it to the output directory
as entry.png. It runs offline and writes the same bytes on every run.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "news.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
