# Friday 5 PM Hotfix — the sharpest one-line commit message

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/sw897636-web/friday-5pm-hotfix-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/sw897636-web/friday-5pm-hotfix-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [Friday 5 PM Hotfix](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) bounty on [make.fun](https://make.fun): a small program that writes one line — the git commit message for a Friday 5 PM production hotfix.

## The line

> Revert bad deploy, checkout takes orders again

46 characters. One defect, one remedy: the bad deploy is reverted, and checkout is taking orders again. No filler, no ticket noise, no exclamation mark — the calm is the wit.

## How it works

`main.py` (Python 3, standard library only) writes the fixed line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It is fully deterministic: run it twice and the output is byte-identical.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.txt` — static copy of the entry line
- `LICENSE` — MIT
