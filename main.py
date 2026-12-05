"""One-line entry for the make.fun bounty "The Nightshift Tagline Contest" — up to 100 characters and fewer than 15 words."""

import os

MAX_CHARS = 100
ENTRY_LINE = 'Nightshift: the x402 economy, counted on-chain and corrected in public.'


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    assert len(ENTRY_LINE.split()) < 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
