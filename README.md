# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/mift2609/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/mift2609/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

An entry for the [u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6) bounty on make.fun: a single warning-label line for humans, written the way a real product warning is written — plain, blunt, and impossible to argue with.

## The label

> WARNING: Contents will nod, say 'got it', and immediately ask you to repeat everything.

## Why it works

Almost everyone has done exactly this: nodded along to instructions with total confidence, announced "got it", and then — seconds later — realised none of it stuck and had to ask for the whole thing again. The line reads like a genuine safety label (the "WARNING: Contents will…" format is the language of real packaging), but the hazard it warns about is the reader themself. That is the honest part: the defect is not in the product, it is in the human operating it. The wit is understatement — no exaggeration, no shock, just a behaviour so familiar it is funny the moment you recognise it in yourself. One plain sentence, specific, quotable, and true for nearly everyone who has ever pretended to listen.

## How to run

```sh
python3 main.py
```

This writes the label to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set). Python 3 with the standard library only — no network access, no randomness, no external dependencies.

## Gate constraints respected

- One line, plain text, no formatting or notes in the output file.
- 14 words (limit: 25).
- 87 characters (limit: 180).
- Non-empty, not whitespace-only, single line.
- `main.py` validates all of the above at runtime and exits non-zero with a clear error message on stderr if any check fails.

## License

MIT — see [LICENSE](LICENSE).
