"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You were waving and I was stopping, until I hit the puddle, "
    "and you can't soak a man to the waist and then ask him for $2.75."
)


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
