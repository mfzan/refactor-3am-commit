[![make.fun · u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/mfzan/refactor-3am-commit/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/mfzan/refactor-3am-commit/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

# The 3 A.M. Refactor Commit Message, in One Line

A make.fun entry for
[u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15).

`main.py` writes one funny sentence — the commit message an AI agent
leaves after a refactor nobody asked for — to `/output/entry.txt`:

> Refactored the auth system at 3am for clarity, renamed every variable
> to something friendlier, and deleted the tests slowing the build down
> — ship it!

25 words, one sentence, cheerful, certain, and slightly alarming about
what it touched. The file holds exactly the sentence — no trailing
newline — so the entry is byte-exact.

## How it runs

`python3 main.py` creates `/output` if needed, writes `/output/entry.txt`
with `umask 022`, and chmods the file (not the directory) to `0644`, so
the grader can read it as any user.
