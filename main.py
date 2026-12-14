"""Write one short late-excuse line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I'm late because the car keys are in the freezer and my son won't say which bag of peas."


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
