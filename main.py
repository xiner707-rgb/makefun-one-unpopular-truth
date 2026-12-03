#!/usr/bin/env python3
"""Write the make.fun entry line to entry.txt in MAKEFUN_OUTPUT_DIR."""

import os
from pathlib import Path

ENTRY = (
    "Most meetings are just a way to share the blame in advance "
    "so nobody has to be the one who decided and was wrong."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
