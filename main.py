#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — make.fun entry.

Writes exactly one funny one-line text message from a bank account to
its owner at 2 A.M. after an impulse purchase (139 characters, one
line, within the under-180-character gate) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or to /output/entry.txt when that environment
variable is unset or empty.
Standard library only; no network access. The output file is left
readable by every user (0644), as the grader reads it as another user.
"""

import os
import stat
from pathlib import Path

# The entry: 139 characters, one line.
ENTRY = "It's 2:07 a.m. You paid $612 for a 'certified haunted' rocking chair. I was holding rent money. Now I hold $19.43 and, apparently, a ghost."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
