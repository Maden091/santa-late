"""Santa's Late Delivery Excuse — one-line entry."""

import os
from pathlib import Path

LINE = "I accepted cookies at every house, so now the sleigh is installing an update."


def write_entry_file(line):
    """Mirror the printed line into MAKEFUN_OUTPUT_DIR/entry.txt when set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")


def main():
    print(LINE)
    write_entry_file(LINE)


if __name__ == "__main__":
    main()
