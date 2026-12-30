"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

LIMIT = 280

# "So I kept going" stays because a puddle alone does not say that the bus
# never stopped, and that is the thing it has to excuse.
# "Exact change" comes last because it is what a bus really asks for, and the
# pettiest thing one could say to somebody it has just soaked.
LINE = (
    "I saw you waving, but I hit the puddle, so I kept going, "
    "because you can't soak a person to the waist "
    "and then ask for exact change."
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
