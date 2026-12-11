"""Write the Moon's one-line review of Earth."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "I've pulled Earth's tides for four billion years. "
    "Its cleverest species still pays extra for the splash zone."
)


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


def main() -> None:
    if (
        not ENTRY_TEXT.strip()
        or len(ENTRY_TEXT) > 140
        or ENTRY_TEXT.splitlines() != [ENTRY_TEXT]
    ):
        raise ValueError("The review must be one nonblank line of at most 140 characters.")
    write_entry()


if __name__ == "__main__":
    main()
