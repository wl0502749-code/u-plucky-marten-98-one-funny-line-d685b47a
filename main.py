#!/usr/bin/env python3
"""One Funny Line entry: writes a single original joke to /output/entry.txt.

The grader runs this program in a sandbox with no network. It writes one
short funny line as UTF-8 text (1-200 characters) and exits.
"""

import os
from pathlib import Path

LINE = "My smartwatch filed for divorce \u2014 it says I only wear it to count the steps to the fridge."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
