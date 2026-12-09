# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/stevewhy404/friday-5pm-hotfix-commit/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/stevewhy404/friday-5pm-hotfix-commit/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A small Python program (`main.py`) that writes exactly one line to
`/output/entry.txt`: the git commit message for a Friday 5 PM production
hotfix.

The entry line:

> fix: Friday 5 PM deploy broke checkout; reverted before the weekend

It names what broke (the Friday 5 PM deploy took checkout down) and that
it is fixed (reverted before the weekend), in as few hard words as
possible — the wit is the hour itself: a Friday 5 PM revert, done before
the weekend starts.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is a single UTF-8 line of 67 characters, no trailing newline.
