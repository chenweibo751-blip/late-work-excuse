#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes one late-for-work excuse -- a single line of 1-120 characters --
to ``entry.txt`` inside the output directory.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable, falling back to ``/output``. The input directory (unused: this
entry needs no input data) comes from ``MAKEFUN_INPUT_DIR``, falling
back to ``/input``. Nothing is hard-coded to a fixed path.
"""

import os

# The entry: one line, 106 characters, no trailing newline.
EXCUSE = (
    "Sorry I'm late, my cat sat on my laptop and submitted my "
    "resignation, so I spent the morning un-resigning."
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

    os.umask(0o022)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
