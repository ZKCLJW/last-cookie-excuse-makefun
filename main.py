"""Last Cookie Excuse: writes one excuse line for the judge.

The joke reframes eating the final Christmas cookie as a promotion,
so the denial lands first and the legend gag closes the line.
"""

import os
from pathlib import Path

EXCUSE = (
    "Technically I didn't take the last cookie; "
    "I promoted it from lonely leftover to Christmas legend."
)


def output_path() -> Path:
    """Return where the harness expects the entry text."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    """Write the single line, creating the output folder if needed."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
