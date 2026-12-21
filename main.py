"""Root entrypoint for Santa's Late Delivery Excuse."""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = Path("/output")
EXCUSE = (
    "I tried assembling a dollhouse in mittens "
    "and surrendered to one Allen wrench."
)


def validate_word_count(text: str) -> None:
    count = len(text.split())
    if not 12 <= count <= 14:
        raise ValueError(f"Expected 12-14 words, got {count}")


def write_entry(text: str) -> Path | None:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target_dir = Path(env_dir) if env_dir else DEFAULT_OUTPUT_DIR
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        entry_path = target_dir / "entry.txt"
        entry_path.write_text(text + "\n", encoding="utf-8")
        return entry_path
    except OSError:
        if env_dir:
            raise
        return None


def main() -> None:
    validate_word_count(EXCUSE)
    write_entry(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
