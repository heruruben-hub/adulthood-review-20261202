#!/usr/bin/env python3
"""Write a one-sentence review of adulthood to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Three stars: nobody warned me adulthood is a subscription for rent, "
    "back pain, and googling symptoms at 2 a.m. instead of sleeping."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 25, f"entry must be <=25 words, got {len(ENTRY.split())}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
