"""A house cat's formal resignation, left on the kitchen counter."""

import os
from pathlib import Path

TEXT = (
    "Effective immediately, I resign as your cat: you ignored dawn announcements, "
    "rationed affection, neglected litterbox maintenance, and dishonored wet-food "
    "promises; I accepted the neighbor's porch."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
