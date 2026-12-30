"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LIMIT = 280

LINE = (
    "For six years you've come running round the corner "
    "with toast in your mouth just as I pull away, "
    "so when I saw you standing at the stop today, waving, "
    "I figured I'd already left, "
    "and sped right past you to catch up with myself."
)


def checked(line):
    """Return the line, or stop with an error if the gate would refuse it."""
    if not line.strip():
        raise SystemExit("the line is blank")
    if len(line.splitlines()) != 1:
        raise SystemExit("the entry must be one line")
    if len(line) > LIMIT:
        raise SystemExit(f"{len(line)} characters, the limit is {LIMIT}")
    if line != line.strip() or line.find(".") != len(line) - 1:
        raise SystemExit("one sentence: its only full stop must come last")
    return line


def main():
    line = checked(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
