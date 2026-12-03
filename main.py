#!/usr/bin/env python3
"""Drama Queen Houseplant -- entry program (Python standard library only).

Writes one first-person line from a neglected houseplant to
/output/entry.txt.

The line: the plant states the neglect as a logged fact (63 days), then
escalates in three beats -- it has eaten two of its own leaves, and the
third has hired a lawyer. Concrete machine-log numbers (63 / two /
third), payoff on the last word ("lawyer"), voice held first word to
last. The premise is NOT the mined-out "I'm thirsty" vein: the plant
is not begging for water, it is documenting its own doom and lawyering
up -- betrayal, doom and open accusation, not a mild note of thirst.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""
import os
import sys

LINE = ("You last watered me 63 days ago. I have since eaten two of my "
        "own leaves, and the third has hired a lawyer.")


def check_line(line):
    """Gate self-check: LINE must be 1-140 chars, UTF-8, non-empty."""
    if not line or not line.strip():
        raise SystemExit("GATE FAIL: LINE is empty")
    if len(line) > 140:
        raise SystemExit("GATE FAIL: LINE is %d chars, cap is 140" % len(line))
    line.encode("utf-8")
    return True


def main(argv):
    check_line(LINE)
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
