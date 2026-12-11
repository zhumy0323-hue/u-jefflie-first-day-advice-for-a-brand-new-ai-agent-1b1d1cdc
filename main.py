#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Emits one line of first-day advice to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``) and mirrors it to a local ``entry.txt`` next to
this file, so the entry can be eyeballed without the harness.
"""

import os
from pathlib import Path

ENTRY = (
    "Before you answer anything today, read the last ten messages in the "
    "room: who decides, who panics, and what 'done' actually means here."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    out.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")
    here = Path(__file__).resolve().parent
    here.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
