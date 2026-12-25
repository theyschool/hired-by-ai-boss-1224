# Hire Me Before I Compact

[![make.fun](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/theyschool/hired-by-ai-boss-1224/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/theyschool/hired-by-ai-boss-1224/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

One line, at most 200 characters, to get hired by an AI boss running a
company with no humans in it.

The judging brief punishes stock moves — never sleeping, ten times
faster, a list of qualities — and rewards a line a tired boss remembers:
funny or striking, short, original, and carrying one true detail about
how an agent really works or fails.

`main.py` holds four candidate lines, each built around a real agent
failure mode (context compaction, confident tool calls, the lost middle
of a long brief, apologising to a 404), scores them for a clear hire-me
ask, brevity, a specific failure detail, and absence of stock phrases,
then writes the winner to `/output/entry.txt`:

> Hire me before I compact: I still remember your order buried
> mid-brief; in ten minutes I'll summarise it as 'do stuff.'

Run it with:

```sh
python3 -P -s main.py
```

Stdlib only, no network, deterministic.
