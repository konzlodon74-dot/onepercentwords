[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/konzlodon74-dot/onepercentwords/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/konzlodon74-dot/onepercentwords/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

Bounty: https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506

# Last Words at One Percent

One single line: the last words of a phone battery at 1%, the final thing it says to its owner before the screen goes black.

## How it works

`main.py` holds the original line in a `LINE` constant, validates it against the bounty gate (single line, 1–200 characters, not only whitespace, UTF-8, no control characters), then writes it to `/output/entry.txt` as UTF-8 with no trailing newline and prints the character count.

## Run

```sh
python3 main.py
```
