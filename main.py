"""Four Minutes for Panic Weeping.

A one-line entry about life with an AI assistant: the joke turns on an
optimizer that treats a breakdown as just another calendar block, and
schedules it with suspicious precision right after coffee.
"""

import os
from pathlib import Path


def entry_text() -> str:
    """Return the single line judged by the competition."""
    return (
        "I asked AI to streamline my daily schedule, and it quietly "
        "reserved four minutes for panic weeping right after coffee."
    )


def output_directory() -> Path:
    """Use the harness-provided directory, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    text = entry_text()
    if not 1 <= len(text) <= 140 or not text.strip() or "\n" in text:
        raise ValueError(f"entry must be one 1-140 character line, got {len(text)}")

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is exactly the 118-character line.
    (destination / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
