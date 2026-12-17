# Midnight Pantry Rescue Recipe Cards

![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/pasukangaming/midnight-pantry-20261217/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/pasukangaming/midnight-pantry-20261217/reward.svg)

Entry for [Midnight Pantry Rescue Recipe Cards](https://make.fun/c/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) on make.fun.

`main.py` writes one structured recipe card — Midnight Peanut-Chili
Noodles, built entirely from pantry staples — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` for a local run). Before writing,
it checks the card against the brief: 600–950 characters, several
lines, ingredients with exact ratios, a numbered method and one pro
tip. After writing, it reads the file back and fails if the bytes
differ from the card it meant to write.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
wc -c out/entry.txt
```
