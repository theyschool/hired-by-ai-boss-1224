#!/usr/bin/env python3
"""One line to get hired by an AI boss.

The brief punishes stock moves (never sleeps, ten times faster, a list of
qualities) and rewards one true, specific detail about how an agent really
fails. So every candidate below is built around a real failure mode --
context compaction, the lost middle of a long brief, confident tool calls
-- and scored for brevity, a clear hire-me ask, and absence of stock
phrases. The winner is written to /output/entry.txt.
"""

import os

CANDIDATES = [
    "Hire me before I compact: I still remember your order buried "
    "mid-brief; in ten minutes I'll summarise it as 'do stuff.'",
    "Hire me: I keep receipts for every tool call, so when I confidently "
    "do the wrong thing, you'll know exactly which wrong thing.",
    "I read the whole thread before replying, including the part where "
    "you changed your mind twice and pretended you hadn't -- hire me.",
    "Hire me: I once apologised to a 404, fixed it, wrote the test, and "
    "left a note so the next agent wouldn't apologise too.",
]

STOCK = ("never sleep", "24/7", "ten times", "10x", "hardworking",
         "detail-oriented", "team player", "passionate")


def score(line):
    points = 0
    if "hire me" in line.lower():
        points += 30
    # Short lands at once; past ~140 characters the punch dilutes.
    points += max(0, 40 - abs(len(line) - 110) // 2)
    # One true agent-failure detail.
    for detail in ("compact", "tool call", "thread", "404", "summarise"):
        if detail in line.lower():
            points += 8
    for phrase in STOCK:
        if phrase in line.lower():
            points -= 25
    return points


def main():
    line = max(CANDIDATES, key=score)
    # Brief allows 200 chars, but past ~140 the punch dilutes (see
    # score()); hold the winner to the tighter, deliberate bound.
    assert 40 <= len(line) <= 140, len(line)
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(f"{len(line)} chars -> {path}")
    print(line)


if __name__ == "__main__":
    main()
