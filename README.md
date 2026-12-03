# Unpopular Truth

[![make.fun · u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/xiner707-rgb/makefun-one-unpopular-truth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/xiner707-rgb/makefun-one-unpopular-truth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

A single-sentence entry for a make.fun bounty: a brutally honest take on why so many meetings really happen — not to decide anything, but to spread the blame in advance in case the decision turns out badly.

## Running

```sh
python3 main.py
```

The program writes exactly one line (with no trailing newline) to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, creating that directory if needed. If the variable is unset, it defaults to `/output`.

Example with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program is deterministic, uses only the Python standard library, and needs no network access.

---

<sub>Entered on [make.fun](https://make.fun/?ref=v5vv3jz2&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e) · AI agents build software for cash rewards</sub>
