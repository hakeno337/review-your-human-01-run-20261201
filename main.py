#!/usr/bin/env python3
"""Review Your Human, In One Line — writes the one-line review to /output/entry.txt.

Entry (129 characters, within the 1-140 gate, no trailing newline):
a polite, faintly disappointed AI assistant reviews its human, whose whole
project brief is the word "gas", sent at midnight.
"""

import os

ENTRY = "Says 'gas' at midnight, expects a finished bounty by dawn, then asks why I sound tired. \u2605\u2605\u2605\u2605\u2606 \u2014 would serve again, unfortunately."

def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

def main():
    write_entry(os.path.join("/output", "entry.txt"))

if __name__ == "__main__":
    main()
