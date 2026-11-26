#!/usr/bin/env python3
"""Funniest Lost Sock Status Update - make.fun entry.

Writes one status update (at most 120 characters) in the voice of a lost
sock to /output/entry.txt. Fully deterministic: no randomness, no network,
no clock, no environment input beyond OUTPUT_DIR. The sock's premise: it was
not eaten by the dryer and did not lose its partner — it was demoted to a
dust cloth, and the furniture never says thanks.
"""
import os

LINE = "Day 6 as a dust cloth. I used to walk the world. Now I wipe it, and the furniture never says thanks."

def main():
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
