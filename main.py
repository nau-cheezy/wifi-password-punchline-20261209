#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint (make.fun, program/v1).

Reads the one-line joke from entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the sealed scorer reads.

Gate (from the competition's published rules): /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only white space.
"""

import os
import sys

MAX_CHARS = 140


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()

    # The entry is exactly one line; keep the trailing newline a text file has.
    line = text.rstrip("\n")
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} characters, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(out_path, 0o644)

    # Self-check: what was written must be byte-identical to the entry.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("written output does not match the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
