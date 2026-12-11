"""Write the Moon's one-line review of Earth."""

import os
from pathlib import Path


ENTRY = (
    "I've pulled Earth's tides for four billion years. "
    "Its cleverest species still pays extra for the splash zone."
)


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 140 or ENTRY.splitlines() != [ENTRY]:
        raise ValueError("The review must be one nonblank line of at most 140 characters.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
