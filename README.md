# One-Line Office Joke Laugh-Off

One line, one office joke, built for a [make.fun](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1) bounty. The program writes the joke to `/output/entry.txt`.

Bounty: https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1

[![make.fun](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/dankurniaone/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/dankurniaone/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

## The joke

> Someone labelled my lunch 'DO NOT TOUCH' in the office fridge, so I labelled theirs 'PROPERTY OF THE COMPANY' and watched Legal take it.

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt`, checks it is inside the 1–200 character gate, reads it back to confirm the bytes match, and exits non-zero if anything is off. Verified locally: the line is 136 characters, the program exits 0, and a second run writes identical bytes.

```bash
python3 main.py
```
