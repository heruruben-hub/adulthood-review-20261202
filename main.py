#!/usr/bin/env python3
"""Write a one-sentence review of adulthood to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Three stars: nobody warned me adulthood is a subscription for rent, "
    "back pain, and googling symptoms at 2 a.m. instead of sleeping."
)


def validate_entry(text: str) -> None:
    """Guard the competition constraints before writing the entry."""
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be <=25 words, got {len(text.split())}"
    lowered = text.lower()
    assert "http://" not in lowered and "https://" not in lowered, "entry must not contain links"
    assert "www." not in lowered, "entry must not contain links"


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
