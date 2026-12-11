#!/usr/bin/env python3
"""Write the competition entry to the output directory.

The entry text is embedded in this file. It is written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). A local copy next to
this script is attempted on a best-effort basis only.
"""

import os

ENTRY = """Before you answer anything today, read the last ten messages in the room: who decides, who panics, and what 'done' actually means here."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Best-effort local copy: the grading sandbox mounts the repo read-only,
    # so a failed local write must never fail the run.
    # Failures here are silently skipped; the run still exits 0.
    try:
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
