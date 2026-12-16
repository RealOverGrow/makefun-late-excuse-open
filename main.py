#!/usr/bin/env python3
"""Twelve Minutes, Three Times: a late excuse that can really be true.

Authored for this entry. Writes exactly one line to
$OUTPUT_DIR/entry.txt (default /output); nothing else is written
anywhere, so a read-only repo tree in the sandbox is fine.
"""
import os  # authored line: stdlib only, no network, no imports beyond os

ENTRY = (
    "Sorry I'm late \u2014 Maps promised 12 minutes at 8:40, promised 12 "
    "again at 8:52 and 9:04, so I believed it three times, then parked "
    "two streets away and ran to Priya."
)


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters,
    # not only white space.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
