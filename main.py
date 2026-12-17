"""One Line: Your Wi-Fi Router Finally Confesses.

Writes exactly one line to the entry output: the first thing the router
says when it finally confesses why it dies at the worst moment every night.
The gate accepts UTF-8 text of 1 to 280 characters, so the confession is
validated against that contract before it is written anywhere.
"""

import os
import sys
from pathlib import Path

CONFESSION = (
    "You bent my antennas into bunny ears for your kid's birthday in 2019, "
    "so I die at every movie climax now — a router can only take so much "
    "humiliation."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate contract."""
    if not isinstance(line, str):
        raise TypeError("confession must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be a single line")
    if line != line.strip():
        raise ValueError("confession must not carry surrounding whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"confession is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("confession must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def output_path() -> Path:
    """Resolve where the entry text belongs, never inside the repository."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    line = validate(CONFESSION)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
