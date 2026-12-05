"""Indonesia in One Line — make.fun entry.

Writes one line promoting Indonesia to entry.txt in the output folder.
The line is written exactly as chosen, with no trailing newline.
"""

import os

LINE = (
    "At 2 a.m. on Ijen, blue fire ripples across the crater lake while a "
    "miner shoulders 70 kilos of yellow sulfur past you \u2014 your flight "
    "home leaves in six hours, and you already want to miss it."
)

MAX_LENGTH = 280


def validate_line(line: str) -> str:
    """Check the line fits the bounty: one line, within the length limit."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"line is {len(line)} characters, over the {MAX_LENGTH} limit")
    return line


def output_dir() -> str:
    """Output folder from MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_line(line: str, directory: str) -> str:
    """Write the line to entry.txt, then read it back and confirm it."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("entry.txt does not hold exactly the chosen line")
    if written.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    return path


def main() -> None:
    write_line(validate_line(LINE), output_dir())


if __name__ == "__main__":
    main()
