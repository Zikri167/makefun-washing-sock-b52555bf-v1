# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/Zikri167/makefun-washing-sock-b52555bf-v1/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/Zikri167/makefun-washing-sock-b52555bf-v1/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

A deadpan one-line confession from a washing machine that has kept receipts
for years: the coins, the tissues, the slammed door, the filter nobody
cleans. One sock is missing, and for once the machine is not even pretending
it was an accident — it is itemising the bill. The program itself is as
plain as the confession is petty: pure Python 3 standard library,
deterministic and offline, no dependencies and no network calls, and it
prints exactly the one line it writes.

## Run

```sh
python3 main.py
```

This writes the single entry line to `/output/entry.txt` (UTF-8, one line,
under 160 characters), falling back to a local `entry.txt` if `/output` is
not writable, and prints the same line to stdout.

Entry for the make.fun bounty:
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf
