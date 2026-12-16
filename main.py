"""Sofa Fluff Denial — one picture entry for make.fun.

The artwork (entry.png, 1024x1024) shows a golden retriever sitting
proudly in the middle of a teal sofa whose cushion has exploded:
stuffing worn as a wig, a piece stuck to its nose, one paw resting
casually on the torn seam, and an expression of total innocence.
This program simply hands that image to the grader, byte for byte,
on every run: no network, no randomness, no input.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"

# PNG magic bytes, checked so a corrupted asset fails loudly here
# rather than silently at the gate.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(path: Path) -> bytes:
    """Read the artwork and confirm it is a whole PNG within size."""
    data = path.read_bytes()
    assert data.startswith(PNG_MAGIC), "entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, f"entry.png is {len(data)} bytes, over 1 MiB"
    return data


def output_path() -> Path:
    """Where the grader reads the image; MAKEFUN_OUTPUT_DIR for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) / "entry.png" if override else Path("/output/entry.png")


def main() -> None:
    # The dog denies everything; the program, at least, is honest:
    # it ships exactly the artwork beside it, nothing regenerated.
    data = validate(SOURCE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
