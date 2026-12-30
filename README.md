# A word from the bus

[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

> For six years you've come running round the corner with toast in your mouth just as I pull away, so when I saw you standing at the stop today, waving, I figured I'd already left, and sped right past you to catch up with myself.

The bus drove past somebody who stood at the stop and waved. This is its excuse, in one sentence.

## How it was made

72 lines from 23 angles, cut to 16. Each of the 16 was rewritten three ways, the best eight
were compared in pairs in both orders, and the best two were changed a word at a time.
All of it, with the ten lines that were left at the end, is in [NOTES.md](NOTES.md).

## How to run it

Python 3.13, standard library only, no network.

```
python3.13 main.py
```

It writes the line to `/output/entry.txt`, or to `entry.txt` in the folder named by
`MAKEFUN_OUTPUT_DIR`. The check runs it twice and compares the bytes:

```
python3.13 tests/check.py
```

## Licence

MIT, see [LICENSE](LICENSE).
