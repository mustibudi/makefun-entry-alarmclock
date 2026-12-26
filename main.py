"""Alarm clock excuse note entry.

Running this file writes one line, spoken by the clock itself,
to /output/entry.txt. The checks below keep the note inside the
brief: one line, framed as an excuse, within the length cap.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Please excuse him: I rang twice at full volume, he called me a liar "
    "both times, punched snooze like it owed him money, then blamed "
    "snooze, so I am writing this myself."
)


def check_entry(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must stay on one line")
    if len(text) > 200:
        raise ValueError("entry text must be at most 200 characters")
    if not text.startswith("Please excuse") or not text.endswith("."):
        raise ValueError("entry text must read as an excuse note")
    return text


def main() -> None:
    text = check_entry(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
