#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry (program/v1).

Writes the single chosen one-liner to the output directory and nothing else.
The entry is a fixed string, so the output is byte-identical on every run.
"""

import os
from pathlib import Path

ENTRY = "I replaced my safety training with a sticky note that says 'be nice'."

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    # Validate the entry before writing: exactly one short line, nothing else.
    line = ENTRY.strip()
    if not line or "\n" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > 140:
        raise ValueError("entry must be a short one-liner (<= 140 chars)")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(line + "\n", encoding="utf-8")

    # Verify what landed on disk is byte-identical to the entry.
    if output_path.read_bytes() != (line + "\n").encode("utf-8"):
        raise RuntimeError("output file does not match the entry")


if __name__ == "__main__":
    main()
