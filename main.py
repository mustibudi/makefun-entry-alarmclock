"""Excuse note, written by the clock because nobody else will."""

import os
from pathlib import Path

NOTE = (
    "Dear Ms. Patel, please excuse Daniel: I rang at 6:30, he bargained "
    "for nine more minutes twice, then blamed me in the group chat "
    "\u2014 I resign, effective tomorrow at 6:30."
)
RINGS = ("6:30",)


def main():
    # The ring time opens and closes the note, so keep it honest.
    for ring in RINGS:
        assert ring in NOTE, ring
    assert len(NOTE) <= 200 and "\n" not in NOTE
    dest = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(NOTE, encoding="utf-8")
    dest.chmod(0o644)


if __name__ == "__main__":
    main()
