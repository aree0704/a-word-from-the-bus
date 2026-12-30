# A word from the bus

[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/aree0704/a-word-from-the-bus/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

> I saw you waving and put it to a vote, and it was fifteen all until your mother put down her shopping, raised her hand, and asked me to speed up.

The bus drove past somebody who stood at the stop and waved. This is its excuse, in one sentence.

## How it was made

72 lines from 23 angles, cut to 16. Each of the 16 was rewritten three ways, the best eight
were compared in pairs in both orders, and the best two were changed a word at a time.
That left a shortlist of ten, with a different line in front.

Then blind readers, AI models from three companies, ranked the lines in three rounds of six.
They put the author's own favourite near the bottom, and a line about doors that make a rude
noise first in the last round. That line was entered first and came 862nd of 2,990 in the
first judged round. The readers' second choice, about a puddle, was entered next.

After that the planning assistant asked the model that the rules name as the judge,
GLM-5.3-Flash, on its own account and with the brief the rules publish, to compare all the
lines written for this entry and 24 new ones in pairs, in both orders. The doors came 24th and
the puddle 38th of the first 39. In the last comparison, ten lines with 72 calls each, five
were level at the top. This line is one of those five, not a clear winner: it is number 8 of
the shortlist, tightened and given a new ending.

The lines written in this session, the cuts and the results are in [NOTES.md](NOTES.md).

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
