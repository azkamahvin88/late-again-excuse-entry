#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny excuse for arriving late to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
then reads the file back and verifies it matches exactly.

Gate: UTF-8 text, 1-140 characters, exactly one sentence
(ending with '.'), not only whitespace.

Usage:
    python3 main.py              # write + verify
    python3 main.py --validate   # gate check only, write nothing
"""

import os
import sys

# The chosen excuse: 78 characters, one sentence.
EXCUSE = "I got stuck behind a funeral procession and it felt rude to overtake the dead."

MIN_CHARS = 1
MAX_CHARS = 140


def gate_failures(text):
    """Return a list of gate failures; empty means the text passes."""
    failures = []
    if not text:
        failures.append("text is empty")
    if len(text) < MIN_CHARS:
        failures.append("text is shorter than %d character(s)" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        failures.append(
            "text is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if text.strip() == "":
        failures.append("text is only whitespace")
    if text != text.strip():
        failures.append("text has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        failures.append("text must be a single line")
    # One sentence: exactly one sentence-ending mark, and it ends the text.
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("text must be exactly one sentence ending with '.'")
    return failures


def validate(text):
    """Check the gate without writing any file."""
    failures = gate_failures(text)
    if failures:
        for failure in failures:
            print("FAIL: %s" % failure, file=sys.stderr)
        return 1
    print("OK: %d characters, single sentence, gate passed." % len(text))
    return 0


def write_entry(text, out_dir):
    """Write text to entry.txt, read it back, confirm an exact match."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("FAIL: entry.txt does not match the sentence", file=sys.stderr)
        return 1, path
    return 0, path


def main(argv):
    if "--validate" in argv:
        return validate(EXCUSE)
    failures = gate_failures(EXCUSE)
    if failures:
        for failure in failures:
            print("FAIL: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    code, path = write_entry(EXCUSE, out_dir)
    if code != 0:
        return code
    print("Wrote %s (%d characters), verified exact match." % (path, len(EXCUSE)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
