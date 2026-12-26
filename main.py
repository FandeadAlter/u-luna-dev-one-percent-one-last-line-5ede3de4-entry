#!/usr/bin/env python3
"""Mom Is Calling, I'd Rather Die.

Writes one exact last line, composed for a phone at 1%, to entry.txt
in OUTPUT_DIR (or /output when OUTPUT_DIR is not set).
"""

import os
from pathlib import Path

LINE = "I'm at 1%. Your mom is calling. I'll let it ring out. I'd rather die than hear why you didn't pick up."


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
