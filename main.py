#!/usr/bin/env python3
"""9.98 km — Twenty Meters Left.

A make.fun entry: one last line, written exactly as specified.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "You're at 9.98 km of your first 10K; I have twenty meters left in me, "
    "I'm just shutting down now so Strava never believes you."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 159, f"entry length out of range: {len(ENTRY_TEXT)}"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
