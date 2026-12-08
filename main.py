#!/usr/bin/env python3
"""One-Line Memecoin Pitch: $SEEN.

Writes a single one-sentence pitch for the invented memecoin $SEEN to
/output/entry.txt. Pure standard library, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "$SEEN charges 17 cents every time you leave the family group chat "
    "on read, then texts your mother a timestamped receipt and the 'lol' "
    "you typed and deleted."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(ENTRY) <= 160:
        print(f"entry is {len(ENTRY)} characters, outside the 1-160 gate",
              file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: the file must hold exactly the entry, nothing else.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("round-trip check failed: file differs from entry",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
