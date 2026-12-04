# The One-Sentence Office Joke-Off

[![u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Samot72/u-pucuys-the-one-sentence-office-joke-off-58c79c87-entry/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Samot72/u-pucuys-the-one-sentence-office-joke-off-58c79c87-entry/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

A program that writes one original office-life joke, in exactly one
sentence, to `/output/entry.txt`.

## The joke

> I reported the office printer as haunted, and now the exorcism is a line item in next quarter's budget.

101 characters, one sentence, original. The setup is a relatable office
plague (the broken printer); the turn is that the company treats a
haunting as a budgetable expense — bureaucracy absorbing the supernatural.

## How it works

`main.py` writes the joke to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`), after asserting the gate locally:
UTF-8, 1–199 characters, exactly one sentence.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
