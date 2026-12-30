"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LIMIT = 280

# "Sailed right past" is there because the first wording only said that the bus
# held the noise in, and left the reader to work out that it never stopped.
# The excuse needs the offence in it, and "sailed" keeps the bus dignified
# for the few words before we learn what it was holding in.
LINE = (
    "My doors have made a very rude noise since Tuesday, "
    "and you were waving next to two nuns, "
    "so I sailed right past and held it in until Church Street."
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
