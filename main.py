"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LIMIT = 280

# The mother puts her shopping down first because it makes the reader wait, and
# because a person who frees a hand to vote has thought about it.
# The raised hand alone could still be a vote for stopping. What she asks for
# settles it, says that the bus went by, and is worse than a plain no.
LINE = (
    "I saw you waving and put it to a vote, "
    "and it was fifteen all until your mother put down her shopping, "
    "raised her hand, and asked me to speed up."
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
