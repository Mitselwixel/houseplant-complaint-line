#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).
"""

import os
import sys

LINE = "I've survived a week on humidity and spite. Water me, or start shopping for my plastic replacement."

MAX_CHARS = 140
MAX_WORDS = 20


def check(line):
    if not line or line != line.strip():
        return "line must not be empty and must have no leading/trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    chars = len(line)
    if chars < 1 or chars > MAX_CHARS:
        return "line is %d characters, must be 1-%d" % (chars, MAX_CHARS)
    words = line.split()
    if len(words) > MAX_WORDS:
        return "line is %d words, must be at most %d" % (len(words), MAX_WORDS)
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "line is not valid UTF-8: %s" % exc
    return None


def main():
    error = check(LINE)
    if error:
        print("self-check failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("self-check failed: entry.txt is not byte-identical to the line", file=sys.stderr)
        return 1
    if written.decode("utf-8") != LINE:
        print("self-check failed: entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print("wrote %s: %d characters, %d words" % (path, len(LINE), len(LINE.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
