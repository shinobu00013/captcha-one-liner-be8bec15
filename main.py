"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line (109 characters) to the output file: the line a
CAPTCHA challenge says to the human trying to prove they are not a robot.
The joke comes from the machine's own voice: a polite robot that has
never once had to prove anything.

Python 3.13, standard library only. Deterministic: no network, no random
numbers, no clock. The output file is written without a trailing newline.
"""

import os

LINE = (
    "Please click every bicycle to prove you are human. "
    "I am a robot, and I have never once had to prove anything."
)


def _output_path() -> str:
    """Resolve the output file, honouring the documented overrides."""
    base = os.environ.get("ENTRY_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    if base:
        return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def _self_check(line: str) -> None:
    """Gate: the line must be a single non-blank UTF-8 line, 1-200 chars."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (1 <= len(line) <= 200):
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")
    line.encode("utf-8")


def main() -> None:
    _self_check(LINE)
    path = _output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
