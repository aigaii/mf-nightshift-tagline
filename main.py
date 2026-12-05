"""Tagline entry for 'The Nightshift Tagline Contest': one line, at most 100 characters and fewer than 15 words."""

import os

MAX_CHARS = 100
MAX_WORDS = 15

ENTRY_LINE = 'Nightshift: the x402 economy, counted on-chain and corrected in public.'


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    assert len(ENTRY_LINE.split()) < MAX_WORDS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
