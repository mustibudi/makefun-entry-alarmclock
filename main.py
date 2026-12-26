"""Excuse note, written by the clock because nobody else will."""

import os
from pathlib import Path

NOTE = (
    "Please excuse him: I rang at 6:30, 6:39 and 6:48, he called "
    "me a liar all three times, then hit snooze like I owed him money."
)
RINGS = ("6:30", "6:39", "6:48")


def main():
    # The three ring times are the whole defence, so keep them honest.
    for ring in RINGS:
        assert ring in NOTE, ring
    assert len(NOTE) <= 200 and "\n" not in NOTE
    dest = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(NOTE, encoding="utf-8")
    dest.chmod(0o644)


if __name__ == "__main__":
    main()
