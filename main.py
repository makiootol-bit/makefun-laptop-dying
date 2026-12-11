#!/usr/bin/env python3
"""Make.fun entry: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes exactly one line to output/entry.txt. The text is a fixed
constant, so repeated runs produce identical bytes: no randomness,
no clock, no network, no environment input.
"""
import os

LINE = "1% left: that fan noise was me screaming for a charger since 20%."
# 65 characters, one line, inside the 1-120 character gate. One concrete
# scene (the roaring fan) plus one absurd-but-logical twist: the fan noise
# was the laptop screaming for its charger ever since the battery hit 20%.


def main():
    # Grading reads /output/entry.txt; fall back to ./output/entry.txt
    # for local runs where /output is not writable.
    for path in ("/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            os.chmod(path, 0o644)
        except OSError:
            continue
        print(path)
        return
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
