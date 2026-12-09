"""ETH Tomorrow: Sharpest Price Call Wins.

Entrypoint: writes the fixed entry text to <OUTPUT_DIR>/entry.txt
(default /output). Deterministic, dependency-free, no network.

The entry is a two-sentence call on ETH for the next trading day:
one direction (long), one specific checkable catalyst (the Fed's
Dec 10 rate cut and dot plot), and one exact invalidation price
(a daily close below $1,400). It is validated against the
competition gate (UTF-8 text, 1-240 characters, not only
whitespace) before it is written, so a bad entry can never
silently reach the scorer.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "Long ETH: after falling 13% in a week to $1,437, a dovish Fed rate cut "
    "and dot plot on Dec 10 lifts risk assets and ETH rallies. "
    "Invalidated by a daily close below $1,400."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8
# text of 1 to 240 characters, not only white space.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 240

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the directory entry.txt goes to.

    Honors OUTPUT_DIR when set (ignoring a blank value), otherwise
    falls back to the sandbox default /output.
    """
    raw = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path(DEFAULT_OUTPUT_DIR)


def validate_entry(text: str) -> None:
    """Fail loudly if the entry would not pass the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    n = len(text)
    if not MIN_ENTRY_CHARS <= n <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {n} characters, outside the gate "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )


def write_entry(out_dir: Path) -> Path:
    """Write the validated entry and return the file path."""
    validate_entry(ENTRY)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / OUTPUT_FILENAME
    path.write_text(ENTRY, encoding="utf-8")
    return path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
