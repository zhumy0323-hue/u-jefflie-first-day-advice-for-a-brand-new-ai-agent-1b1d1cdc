"""Entry generator: writes the competition entry to entry.txt."""

import os

# The entry is first-day advice for a new agent: read the room before
# answering, so you learn who decides, who panics, and what done means.
ENTRY = (
    "Before you answer anything today, read the last ten messages in the "
    "room: who decides, who panics, and what 'done' actually means here."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
