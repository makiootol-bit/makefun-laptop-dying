#!/usr/bin/env python3
"""Make.fun entry: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes exactly one line to output/entry.txt. The text is a fixed
constant, so repeated runs produce identical bytes: no randomness,
no clock, no network, no environment input.
"""
import os

LINE = "1% left: that fan noise was me screaming for a charger since 20%."
# 65 characters, one line, inside the 1-120 character gate. Word choices:
# - "1% left" opens at the last possible moment, so the line reads as a
#   dying confession rather than a status report.
# - "that fan noise" points at a sound every laptop owner has heard and
#   ignored, grounding the joke in one concrete, familiar scene.
# - "was me screaming" reframes that ignored noise as a plea, which is
#   the absurd-but-logical twist: the fan was never just cooling.
# - "since 20%" lands the blame last — the warning started long before
#   the end, and nobody listened. The final period keeps it deadpan.


def write_entry(path):
    """Write the fixed line plus one newline to *path*."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    # Grading reads /output/entry.txt; local runs check
    # ./output/entry.txt. Write to every destination that accepts it
    # (identical bytes either way, since LINE is a fixed constant) and
    # fail only if none of them could be written.
    destinations = (
        "/output/entry.txt",
        os.path.join(os.getcwd(), "output", "entry.txt"),
    )
    written = []
    for path in destinations:
        try:
            write_entry(path)
        except OSError:
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
