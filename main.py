"""Alarm clock excuse entry for make.fun.

Writes one funny line, in the guilty alarm clock's own voice,
to entry.txt inside the output directory the scorer provides.
"""

import os
from pathlib import Path

LINE = (
    "I set a backup alarm for myself, snoozed that too, and now "
    "the coffee maker is threatening to testify against us both."
)

MAX_CHARS = 160


def output_path():
    """Return where the entry text belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    assert LINE == LINE.strip() and "http" not in LINE.lower()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
