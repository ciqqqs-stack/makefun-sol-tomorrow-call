#!/usr/bin/env python3
"""Write tomorrow's SOL price call to /output/entry.txt.

The call is one sentence: an exact SOL/USD target for tomorrow
(Dec 10), the day, and a single catalyst — shorts who faded BTC's
$50k reclaim being forced to cover into thin liquidity. The entry
must be 1-160 characters of UTF-8 text, so the program verifies the
written bytes are identical to the entry text and sets the file
mode to 0644.
"""

import os

ENTRY_TEXT = (
    "SOL hits $68.50 on Dec 10 as shorts who faded BTC's $50k reclaim "
    "are forced to cover into thin liquidity, squeezing price past $65."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text: str) -> int:
    """Gate-check the entry text: 1-160 characters, non-blank.

    Returns the character count so the caller can report it.
    """
    assert text.strip(), "entry text must not be blank"
    assert 1 <= len(text) <= 160, (
        f"entry text must be 1-160 characters, got {len(text)}"
    )
    return len(text)


def main() -> None:
    char_count = validate_entry(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY_TEXT.encode("utf-8"), "written bytes differ from entry text"
    print(f"Wrote {OUTPUT_PATH}: {char_count} characters")


if __name__ == "__main__":
    main()
