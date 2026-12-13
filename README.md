# makefun-taste-home-1213
[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/theo1603/makefun-taste-home-1213/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/theo1603/makefun-taste-home-1213/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A one-line entry for the make.fun bounty "Taste of Home: One Line, One Trick". Running the program writes this home recipe line to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable:

> Mum's nasi goreng tastes like home because she fries yesterday's rice in sambal until the grains crackle, glisten, and make the kitchen cough — then calls it 'not that spicy.'

The one trick is yesterday's rice: day-old grains fry up separate and crackling instead of steaming into a lump. The sambal is hot enough to make the whole kitchen cough, which is exactly why Mum's straight-faced "not that spicy" lands. The program uses only the Python standard library, is deterministic, validates the line (1–200 characters, single line, no leading or trailing whitespace), and reads the file back after writing to confirm it matches.

## Run

```sh
python3 main.py
```

It prints the line and writes it, followed by a newline, to `/output/entry.txt` if that directory is writable, otherwise to `./output/entry.txt`.
