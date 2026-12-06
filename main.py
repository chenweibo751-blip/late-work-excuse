#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse, one line of 1-120 characters,
to ``entry.txt`` in the output directory.

The output directory comes from ``MAKEFUN_OUTPUT_DIR`` (falling back to
``/output``); the input directory is unused by this entry and comes from
``MAKEFUN_INPUT_DIR`` (falling back to ``/input``). Nothing is hard-coded
to a fixed path.

The output directory itself is never chmodded: on the grader it is a
root-owned mount, so chmodding it fails with EPERM. Only the file this
program creates gets an explicit mode.
"""

import os

# The entry: one line, 118 characters, no trailing newline.
# A smart lock that mistakes its owner for an intruder, and the owner
# having to prove who they are to their own front door.
EXCUSE = (
    "Sorry I'm late \u2014 my smart lock decided I was an intruder, "
    "so I spent an hour proving my identity to my own front door."
)
MAX_CHARS = 120


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # This entry reads no input data.

    line = EXCUSE
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"excuse is {len(line)} characters, outside 1-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if line != line.strip() or not line.strip():
        raise SystemExit("excuse must not be blank or padded with whitespace")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in line):
        raise SystemExit("excuse must not contain control characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")

    os.umask(0o022)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            raise SystemExit("written entry does not round-trip byte-exactly")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
