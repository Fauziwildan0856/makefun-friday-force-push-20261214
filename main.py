#!/usr/bin/env python3
"""Entry for make.fun's "Friday Force-Push Excuses" bounty.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads it back and verifies the gate:
UTF-8, exactly one line, 1-200 characters, no edge whitespace,
and the required phrases present.
"""

import os
import sys

ENTRY = (
    "I force-pushed main on Friday to make the diff reviewable: "
    "it now deletes 312 lines and adds one \u2014 "
    "'TODO: restore everything Monday.'"
)

REQUIRED_PHRASES = ("force-pushed", "main", "Friday", "312 lines", "TODO")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()

    # Read-back verification against the gate.
    lines = written.splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    line = lines[0]
    assert line == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1-200"
    assert line == line.strip(), "entry has leading/trailing whitespace"
    for phrase in REQUIRED_PHRASES:
        assert phrase in line, f"required phrase missing: {phrase!r}"
    # Tighten the one-line gate: no tabs, no doubled spaces, and the
    # excuse must close on the quoted TODO sentence.
    assert "\t" not in line, "entry contains a tab character"
    assert "  " not in line, "entry contains a double space"
    assert line.endswith("Monday.'"), "entry must end on the Monday TODO"

    print(f"OK: wrote {out_path} ({len(line)} chars, one line)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
