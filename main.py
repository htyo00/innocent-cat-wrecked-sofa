# SPDX-License-Identifier: MIT
"""Copy the innocent-cat image to the output directory."""
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "cat-sofa.jpg"
    assert source.stat().st_size <= 1_048_576, "image exceeds the 1 MiB gate"
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = here / "output"
        out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
