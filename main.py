"""Write the bus's one-sentence excuse."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I saw you waving, but I was nine minutes late, "
    "the timetable called me express, and your raised umbrella "
    "looked so confident I honestly thought you were directing "
    "traffic, not trying to catch me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
