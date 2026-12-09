#!/usr/bin/env python3
"""One-line late excuse writer for make.fun's Late Again bounty.

The program writes a single funny excuse for arriving late into
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the
variable is unset), then reads the file back and confirms the
contents are byte-for-byte the sentence it was told to write.

The entry gate is simple: UTF-8 text, between 1 and 140 characters,
exactly one sentence, and nothing but the sentence itself.

    python3 main.py              write the entry and verify it
    python3 main.py --validate   only check the sentence, write nothing
"""

import os
import sys

LINE = "I got stuck behind a funeral procession and it felt rude to overtake the dead."

LOWER = 1
UPPER = 140


def problems(text):
    """Collect every way `text` breaks the entry gate."""
    found = []
    if text == "":
        found.append("empty text")
    if len(text) < LOWER:
        found.append(f"only {len(text)} characters, need at least {LOWER}")
    if len(text) > UPPER:
        found.append(f"{len(text)} characters, over the {UPPER} limit")
    if text.strip() == "":
        found.append("whitespace only")
    if text.strip() != text:
        found.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("more than one line")
    if not text.endswith(".") or text.count(".") != 1:
        found.append("must be exactly one sentence ending in '.'")
    return found


def show_problems(found):
    for item in found:
        print(f"FAIL: {item}", file=sys.stderr)


def check_only():
    """Validate the sentence without touching the filesystem."""
    found = problems(LINE)
    if found:
        show_problems(found)
        return 1
    print(f"OK: {len(LINE)} characters, one sentence, gate passed.")
    return 0


def emit(text):
    """Write `text` to entry.txt and prove the round trip is exact."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(text)
    with open(target, "r", encoding="utf-8") as back:
        again = back.read()
    if again != text:
        print("FAIL: entry.txt came back different", file=sys.stderr)
        return 1
    print(f"Wrote {target} ({len(text)} characters), verified exact match.")
    return 0


def run(argv):
    if "--help" in argv or "-h" in argv:
        print(__doc__.strip())
        return 0
    if "--validate" in argv:
        return check_only()
    found = problems(LINE)
    if found:
        show_problems(found)
        return 1
    return emit(LINE)


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
