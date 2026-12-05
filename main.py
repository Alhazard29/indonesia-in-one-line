"""Indonesia in One Line — make.fun entry.

Writes one line promoting Indonesia to entry.txt in the output folder.
"""

LINE = (
    "At 2 a.m. on Ijen, blue fire ripples across the crater lake while a "
    "miner shoulders 70 kilos of yellow sulfur past you \u2014 your flight "
    "home leaves in six hours, and you already want to miss it."
)

import os


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line must be 1 to 280 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
