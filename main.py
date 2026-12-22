"""Copy the shipped JPEG bounty artwork to the requested output directory.

Gate contract: the output file is named ``entry.png`` but must contain the
JPEG bytes of the bundled ``entry.jpg`` unchanged (1024x1024, under the
1 MiB cap). This script validates the JPEG start/end markers and size,
then writes the bytes atomically to ``$MAKEFUN_OUTPUT_DIR/entry.png``.
"""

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
    if len(image) > 1_048_576:  # the gate's 1 MiB cap
        raise ValueError(f"Image exceeds the 1 MiB gate cap: {len(image)} bytes")

    output_dir.mkdir(parents=True, exist_ok=True)
    # Write atomically so the gate never sees a partial file.
    tmp = output_dir / ".entry.png.tmp"
    tmp.write_bytes(image)
    os.replace(tmp, output_dir / "entry.png")


if __name__ == "__main__":
    main()
