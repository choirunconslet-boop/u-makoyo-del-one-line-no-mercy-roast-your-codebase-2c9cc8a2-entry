"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
The line names one specific flaw and lands as a joke on first read.
"""

import os

ROAST = (
    "Your side project's utils.py is 4,000 lines long, has no tests, "
    "and is understood by exactly one person: you, at 2am, who swore "
    "he'd refactor it tomorrow."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
