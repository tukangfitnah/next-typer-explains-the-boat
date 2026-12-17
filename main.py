#!/usr/bin/env python3
"""Write the entry text for The One Reply That Ends Any Group-Chat Argument."""

import os
from pathlib import Path

ENTRY = (
    "Everyone stop. Last argument like this, Dad bought a boat. "
    "Next person to type is explaining the boat payments to Mom."
)


def main() -> None:
    # Intent: the boat is the family's known disaster, so naming it makes
    # everyone remember the payments; assigning the explanation to the next
    # typer makes silence cheaper than one more message, and Mom lands last.
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if len(ENTRY.split()) > 25:
        raise ValueError("entry must be at most 25 words")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
