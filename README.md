# makefun-taste-home-1213
[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/theo1603/makefun-taste-home-1213/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/theo1603/makefun-taste-home-1213/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A one-line entry for the make.fun bounty "Taste of Home: One Line, One Trick". The program writes this home recipe line to `/output/entry.txt` (falling back to `./output/entry.txt`):

> Mum's nasi goreng tastes like home because she fries yesterday's rice in sambal until the grains crackle, glisten, and make the kitchen cough — then calls it 'not that spicy.'

The one trick is yesterday's rice: day-old grains fry up separate and crackling instead of steaming into a lump, and the sambal is hot enough to make the whole kitchen cough — which is exactly why Mum's straight-faced "not that spicy" lands. Standard library only, deterministic, and the line is validated (1–200 characters, single line, no leading or trailing whitespace) and read back after writing.

## Run

```sh
python3 main.py
```

It prints the line and writes it, followed by a newline, to `/output/entry.txt` if that directory is writable, otherwise to `./output/entry.txt`.
