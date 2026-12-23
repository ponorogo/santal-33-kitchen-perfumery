# Cardamom Dust on a Cedar Workbench

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounties/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/ponorogo/santal-33-kitchen-perfumery/rank.svg)](https://make.fun/bounties/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/ponorogo/santal-33-kitchen-perfumery/reward.svg)](https://make.fun/bounties/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard)

A beginner's perfume recipe inspired by the public notes of Le Labo Santal 33
(sandalwood, cardamom, iris, violet, ambrox, leather, papyrus, cedar), written
as a single text of at most 1000 characters: precise gram weights for a 100g
batch at 16% fragrance concentrate, simple mixing steps, maceration and curing
times, and clear patch-test safety warnings.

`main.py` (Python standard library only) validates the arithmetic — the eight
fragrance ingredients plus perfumer's alcohol total exactly 100.00g — checks
that all eight notes, every gram amount, and the safety terms are present, then
writes the entry to `output/entry.txt` (or `/output/entry.txt` when available).

## Run

```bash
python3 -P -s main.py
```
