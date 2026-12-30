# A word from the bus

[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

> I saw you waving, but I hit the puddle, so I kept going, because you can't soak a person to the waist and then ask for exact change.

The bus drove past somebody who stood at the stop and waved. This is its excuse, in one sentence.

## How it was made

72 lines from 23 angles, cut to 16. Each of the 16 was rewritten three ways, the best eight
were compared in pairs in both orders, and the best two were changed a word at a time.
That left a shortlist of ten, with a different line in front.

Then blind readers, AI models from three companies, ranked the lines in three rounds of six.
They put the author's own favourite near the bottom. First in the last round was a line about
doors that make a rude noise, which was entered first; this one, second on the shortlist, came
second there, after it had been shortened and given "exact change" as its ending.
The lines, the cuts and the readers' result are in [NOTES.md](NOTES.md).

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
