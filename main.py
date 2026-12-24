"""Emit the final competition entry line for the Wi-Fi router excuse contest."""

import os
from pathlib import Path

MAX_LENGTH = 160
ENTRY = 'You asked "can you hear me?" 11 times with 0% packet loss; I dropped you because they could.'


def validate(entry: str) -> str:
    """Validate that entry is a single, non-blank UTF-8 line within 160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line with no line breaks.")
    if not entry.strip():
        raise ValueError("Entry must not be blank.")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"Entry must be at most {MAX_LENGTH} characters, got {len(entry)}.")
    entry.encode("utf-8")
    return entry


def main() -> None:
    """Validate the entry line and write it to entry.txt in the output directory."""
    line = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(f"{line}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
