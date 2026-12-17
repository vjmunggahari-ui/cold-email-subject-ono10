"""Write the cold-email subject-line formula entry to entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Formula: [Company] losing people at [step]: [counted friction]? "
    "Verify the friction yourself before sending. "
    "Example: Northwind losing buyers at checkout: 14 fields before payment?\n"
)


def main() -> None:
    assert TEXT.endswith("\n") and TEXT.count("\n") == 1
    assert len(TEXT.split()) < 40, len(TEXT.split())
    assert 1 <= len(TEXT) <= 280, len(TEXT)

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
