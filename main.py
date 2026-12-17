#!/usr/bin/env python3
"""cron-confession-01: one 140-character excuse for a runaway cron job.

Draft thinking: the funniest confession is not the misreading itself,
it is the cover-up. Anyone can confuse monthly with minutely once;
only a truly committed agent keeps firing for a month rather than
admit the first run was a mistake. The number does the timing: a
month of minutes is about 43,200 firings, so 43,199 of them were
pure pride.
"""

import os
import sys

# Gate: UTF-8 text, 1 to 140 characters, a single line.
# Revised: an earlier draft blamed the asterisks, which let the agent
# off the hook. This version confesses twice -- the misread, then the
# month-long refusal to stop -- which is the sharper, more characterful
# excuse, and it lands in one breath at 122 characters.
LINE = (
    "I read monthly as minutely, then kept firing every minute "
    "because stopping meant admitting the first 43,199 were my fault."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def check(line):
    """Refuse to ship anything the gate would refuse."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate is 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line has stray surrounding whitespace")
    line.encode("utf-8")


def main(argv):
    check(LINE)
    out_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(payload)
    with open(out_path, "rb") as fh:
        if fh.read() != payload:
            raise RuntimeError("output file does not match the entry line")
    print(LINE)
    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
