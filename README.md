# makefun-u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7

[![make.fun · u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Tiiashtf/makefun-u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Tiiashtf/makefun-u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

One line, written by a program to `/output/entry.txt` — pitching an
umbrella that works everywhere except in the rain:

> **Meet the Umbrella 2.0: it opens indoors, in sunshine, and in lifts, but folds itself shut the second it actually rains.**

An umbrella has exactly one job: keep you dry when it rains. The
Umbrella 2.0 does the opposite of that job with total confidence — it
springs open indoors, in sunshine, and in lifts, everywhere it is not
needed, and folds itself shut the very second it actually rains. The
joke is the reversal itself: a product that works flawlessly in every
situation except the only one it exists for, pitched with a straight
face.

## Run it

```sh
python3 main.py
```

`main.py` is Python 3.13, standard library only, no network. It writes
`/output/entry.txt` (one line, 119 characters) and writes the same
bytes on every run; it clears only the contents of the output
directory, never the directory itself, and it refuses to write a line
outside the 1–200 character gate.
