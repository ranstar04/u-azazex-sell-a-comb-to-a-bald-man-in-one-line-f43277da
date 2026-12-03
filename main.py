"""Sell a Comb to a Bald Man in One Line.

The sales line lives in entry.txt next to this script. This program
loads it, checks it against the bounty gate (UTF-8 text, 1 to 199
characters, not only whitespace, a single line), and hands the checked
line to the output step below. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 199


def read_line():
    """Return the raw text of entry.txt beside this script."""
    script_dir = Path(__file__).resolve().parent
    return (script_dir / "entry.txt").read_text(encoding="utf-8")


def gate(line):
    """Enforce the bounty gate and return the cleaned single line."""
    clean = line.strip()
    if not clean:
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(clean) > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, over the %d limit"
            % (len(clean), MAX_CHARS)
        )
    if "\n" in clean or "\r" in clean:
        raise SystemExit("gate failed: entry must be a single line")
    return clean


def deliver(clean):
    """Write the checked line to $MAKEFUN_OUTPUT_DIR/entry.txt.

    Defaults to /output when the variable is unset, and creates the
    output directory first when it does not exist yet.
    """
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(clean + "\n", encoding="utf-8")
    return target


def main():
    line = gate(read_line())
    target = deliver(line)
    print("entry OK: %d characters" % len(line))
    print("wrote %s" % target)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
