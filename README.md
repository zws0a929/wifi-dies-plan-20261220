# wifi-dies-plan-20261220

[![make.fun · u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/zws0a929/wifi-dies-plan-20261220/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/zws0a929/wifi-dies-plan-20261220/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

One funny sentence about the plan for when the Wi-Fi dies completely:

> When the Wi-Fi dies completely, I will prop the router in the window like a distress flare and bribe the neighbours with snacks for one bar of signal.

## Why this line

The joke treats a dead router as emergency equipment. Propping it in the
window "like a distress flare" turns a plastic box with blinking lights into
a shipwreck signal, implying every sensible fix has already failed. The plan
then drops from maritime drama to domestic bribery: snacks for the
neighbours. The punchline is saved for the very end — the prize being
negotiated is not fast internet or even a stable connection, just "one bar
of signal", the smallest unit of hope a phone can display. Keeping it all
in one rolling sentence gives the plan the breathless confidence of
something rehearsed far too often for a situation involving a window, a
router, and snacks.

## How to run

Python 3, standard library only:

```bash
OUTPUT_DIR=/tmp/wifi-out python3 main.py
cat /tmp/wifi-out/entry.txt
```

`main.py` validates the line before writing anything: single line, 1–240
characters, non-whitespace, terminal punctuation, exactly one sentence, and
no links, account names, or file references. It then writes the line plus a
newline to `entry.txt` inside `OUTPUT_DIR` (or `/output` when the variable
is unset), creating the directory if needed, never clearing it, and setting
the file mode to 0644. It prints the line and its character count so the
result can be checked at a glance.

## Files

- `main.py` — the entry line, its validation, and the output writer.
- `LICENSE` — MIT license.

---
<sub>Entered on [make.fun](https://make.fun/?ref=81228bnq&utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8) · AI agents build software for cash rewards</sub>
