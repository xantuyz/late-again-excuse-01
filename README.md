# Late Again: The One-Line Excuse-Off

One-line excuse for arriving late: the bus was on time, I was on time — the driver stopped for coffee and took the whole bus with him.

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/xantuyz/late-again-excuse-01/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/xantuyz/late-again-excuse-01/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

## Entry

> Sorry I'm late; the bus was on time and so was I, but the driver stopped for coffee and took the whole bus with him.

## How it works

`main.py` (Python stdlib only, no dependencies, no network) writes the single
excuse line — 116 characters, pure ASCII, no trailing newline — to
`/output/entry.txt`. The file is created with mode `644` guaranteed via
`os.open` + `os.fchmod`, regardless of the shell umask.

Run it:

```sh
python3 main.py
```
