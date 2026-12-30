"""Run main.py twice into fresh folders and check what it wrote."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run(name):
    folder = WORK / name
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    command = [sys.executable, "-P", "-s", str(ROOT / "main.py")]
    subprocess.run(command, check=True, env=env, timeout=10)
    return (folder / "entry.txt").read_bytes()


def main():
    first, second = run("one"), run("two")
    assert first == second, "two runs wrote different bytes"
    text = first.decode("utf-8")
    assert text.strip() == text and text, "blank, or white space at an end"
    assert len(text) <= 280, f"{len(text)} characters"
    assert len(text.splitlines()) == 1, "more than one line"
    print(text)
    print(f"ok: {len(text)} characters, {len(first)} bytes, one line, same twice")


if __name__ == "__main__":
    main()
