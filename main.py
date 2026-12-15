#!/usr/bin/env python3
"""Write the same-face image formula to the grader output directory."""
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(f"entry.txt must be 1-1000 non-blank chars, got {len(text)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the validated text itself so the graded bytes are exactly the
    # stored formula, with no trailing newline added in transit.
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
