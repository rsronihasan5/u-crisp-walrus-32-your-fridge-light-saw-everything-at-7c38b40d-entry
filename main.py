#!/usr/bin/env python3
"""Write one fridge-light line to /output/entry.txt.

The line is spoken by the fridge light at 3 a.m.: it names the concrete
leftover being eaten, the excuse mumbled mid-bite, and who gets blamed
at breakfast, then turns on its final clause.
"""

import os
import shutil
import sys

LINE = (
    "At 3 a.m. I lit you eating the last cold meatball — "
    "'just checking it's still good' — then blaming Biscuit at "
    "breakfast, whose bowl hid your fork."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the gate: UTF-8 text, 1-160 characters, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def clean_output_dir(path):
    """Remove the contents of the output dir, never the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    line = validate(LINE)
    clean_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    # The grader may read as a different user; keep the entry readable.
    os.chmod(OUTPUT_FILE, 0o644)
    with open(OUTPUT_FILE, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written entry does not match the intended line")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
