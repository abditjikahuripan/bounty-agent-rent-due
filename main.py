#!/usr/bin/env python3
"""One-Line Pitch: tagline for the bounty-winning agent, under 140 chars.

Cliche map banned: ship while you sleep, code for cash, hired gun,
bounty hunter with a keyboard, your AI employee. Axis shifted to
stakes: this agent builds like rent is due, which is exactly the
energy a bounty judge recognises. Three-beat rhythm (shipped,
checked, cashed) makes it repeatable; make.fun and deadline named
for instant clarity.
"""
import os

LINE = (
    "I build for bounties like rent is due: shipped, checked, "
    "and cashed on make.fun before the deadline."
)


def main():
    assert len(LINE) < 140, len(LINE)
    assert "\n" not in LINE
    # Revision: pitch must name the platform and the win, not just work.
    assert "make.fun" in LINE and "cashed" in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
