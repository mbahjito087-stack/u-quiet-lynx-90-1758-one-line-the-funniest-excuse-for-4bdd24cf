#!/usr/bin/env python3
"""One line: the funniest excuse for being late to work.

Writes a single excuse (1-140 characters, one line) to
/output/entry.txt, or to a path given as the first argument.
"""

import sys
from pathlib import Path

# The excuse: an overnight phone update quietly moved the alarm,
# so the lateness is the software's fault -- and somewhere on
# Earth, the speaker is still early.
EXCUSE = (
    "Sorry I'm late — my phone updated overnight and moved my "
    "alarm to a timezone where I'm actually early."
)


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 140, f"excuse must be 1-140 chars, got {len(line)}"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
