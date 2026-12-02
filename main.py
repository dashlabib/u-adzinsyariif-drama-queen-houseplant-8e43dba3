#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun bounty u-adzinsyariif-drama-queen-houseplant-8e43dba3.

Writes one dramatic, funny single line in the voice of a houseplant nobody
has watered to /output/entry.txt.

The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
only white space. The house judge then compares the line against the other
entries two at a time: on-subject complaint first, then drama, then humor,
then voice, then freshness.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

# The entry: Day 23 of neglect, counted with absurd precision; the plant has
# begun photosynthesizing out of pure spite, and its revenge is already
# planned — it will haunt the owner's other plants first. Betrayal, doom and
# wounded dignity in one voice, with the turn landing at the end.
# 135 characters. Written with no trailing newline: the judge reads the text
# exactly as written.
LINE = "Day 23 without water: I have begun photosynthesizing out of spite, and I have already picked which of your other plants to haunt first."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The gate's limits, from the bounty rules.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry text against the gate. Returns a list of problems."""
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text.strip() == "":
        problems.append("entry is only white space")
    if text != text.strip():
        problems.append("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if "  " in text:
        problems.append("entry has a double space")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            problems.append("entry holds a control character U+%04X" % ord(ch))
            break
    if "\u00a0" in text or "\u200b" in text or "\ufeff" in text:
        problems.append("entry holds a non-breaking, zero-width or BOM character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not UTF-8 text")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("INVALID: %s" % problem, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


def self_test():
    """Validate the entry and report the gate result. No file is written."""
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("FAIL: %s" % problem)
        return 1
    print(
        "PASS: %r is %d characters, within the %d-%d gate, no trailing newline"
        % (LINE, len(LINE), MIN_CHARS, MAX_CHARS)
    )
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
