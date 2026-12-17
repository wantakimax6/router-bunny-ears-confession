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

# Markers that keep the line in the router's own voice: the hardware it
# mentions and the failure it confesses to. If a future edit drops the
# router's perspective, validation fails instead of shipping a generic line.
ROUTER_VOICE_MARKERS = ("antennas", "router")
ROUTER_FAILURE_MARKERS = ("die at every movie climax",)

# The gate wants one confessional line, not a link drop.
URL_HINTS = ("http://", "https://", "www.", "://")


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
    if "\t" in line:
        raise ValueError("confession must not contain tab characters")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("confession must not contain control characters")
    if "  " in line:
        raise ValueError("confession must use single spaces between words")
    lowered = line.lower()
    for hint in URL_HINTS:
        if hint in lowered:
            raise ValueError("confession must not contain a URL or link")
    for marker in ROUTER_VOICE_MARKERS + ROUTER_FAILURE_MARKERS:
        if marker not in lowered:
            raise ValueError(
                f"confession lost its router voice: missing {marker!r}"
            )
    if not line.endswith((".", "!", "?")):
        raise ValueError("confession must end with sentence punctuation")
    # UTF-8 round-trip: the bytes written to disk must decode back to the
    # exact same text, so nothing is silently mangled by encoding.
    encoded = line.encode("utf-8")  # raises if not encodable as UTF-8
    if encoded.decode("utf-8") != line:
        raise ValueError("confession does not survive a UTF-8 round-trip")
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
