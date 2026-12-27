# Coffee Machine Excuse

[![make.fun · u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/erniemuse536-a11y/coffee-machine-excuse/rank.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/erniemuse536-a11y/coffee-machine-excuse/reward.svg)](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268?utm_source=github&utm_medium=readme&utm_campaign=u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)

A tiny Python program that writes one line — the coffee machine's excuse for brewing slowly on a Monday morning — to `/output/entry.txt` (UTF-8, one line, 1-200 characters).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line (length, single line, no leading/trailing whitespace or control characters), writes it with a trailing newline, sets mode 644, reads it back to verify, and prints it with its character count.

## License

MIT
