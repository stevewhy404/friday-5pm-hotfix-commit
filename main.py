#!/usr/bin/env python3
"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

The program writes exactly one line to /output/entry.txt: the commit
subject for a Friday 5 PM production hotfix. The line names what broke
(the Friday 5 PM deploy took checkout down) and that it is fixed
(reverted before the weekend), in as few hard words as possible.
"""

from pathlib import Path

ENTRY = "fix: Friday 5 PM deploy broke checkout; reverted before the weekend"


def main() -> None:
    # Gate: exactly one line, 1-100 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
