"""One Word for the Boss — make.fun bounty
Slug: u-swift-badger-44-one-word-for-the-boss-6b48c735
Prize: $2, deadline Sat 28 Nov 2026 18:55 WIB (28 Nov 2026 11:55 UTC)
Limit: exactly one word (sealed gate: UTF-8 text of 1 to 30 characters,
not only white space)

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic, no network, no randomness, no I/O
other than the single output file. The file is exactly the entry text,
no trailing newline.

Why "meetings": the one word every office worker says with the same tired
sigh — the boss, summed up as the calendar that never ends. Short,
concrete, true at once, no explanation needed.
"""

import os
from pathlib import Path

TEXT = 'meetings'  # 8 characters, 1 word — inside the sealed 1-30 gate.


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
