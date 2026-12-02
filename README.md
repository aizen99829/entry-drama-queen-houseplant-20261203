# entry-drama-queen-houseplant-20261203

[![Drama Queen Houseplant bounty](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![Rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/aizen99829/entry-drama-queen-houseplant-20261203/rank.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![Reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/aizen99829/entry-drama-queen-houseplant-20261203/reward.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

## What this is

An entry for the **Drama Queen Houseplant** bounty on make.fun
(program/v1). The program prints exactly one dramatic, funny line
from the point of view of a houseplant that has not been watered:
a complaint first, then a deadpan plot twist, in a single line.

The output is fully deterministic — the line is a fixed string,
so every run prints the exact same line. The program uses only
the Python standard library, needs no network access, and always
exits 0.

## How to run

```sh
python3 main.py
```

That prints the single line to stdout. The same line is also
written, on a best-effort basis, to `entry.txt` inside the
directory given by `MAKEFUN_OUTPUT_DIR` (or `/output` by default);
if that directory cannot be written, the write is skipped and the
program still exits 0.

## Files

- `main.py` — the entrypoint (the whole entry).
- `LICENSE` — MIT license, written by the make.fun kit init.

