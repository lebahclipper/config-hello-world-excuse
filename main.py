#!/usr/bin/env python3
"""One-line excuse entry: a 400-line config file to print hello world."""

import os
from pathlib import Path

# Final line, tightened so the config joke lands on the last switch.
ENTRY = (
    "I added 400 lines so 'hello world' could survive YAML indentation, "
    "three environments, and a feature flag — then set enabled: false."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 300, "entry must be 1-300 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
