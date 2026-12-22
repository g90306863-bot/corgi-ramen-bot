"""Copy the shipped JPEG bounty artwork to the requested output directory."""

from __future__ import annotations

import os
from pathlib import Path


def main() -> None:
    # Keep the input setting available to the Makefun runtime, even though the
    # bundled artwork lives beside this script.
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    del input_dir

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    source = Path(__file__).resolve().with_name("entry.jpg")
    image = source.read_bytes()

    if len(image) < 4 or image[:2] != b"\xff\xd8" or image[-2:] != b"\xff\xd9":
        raise ValueError(f"Invalid JPEG start or end marker: {source}")

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(image)


if __name__ == "__main__":
    main()
