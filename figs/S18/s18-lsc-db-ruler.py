"""S18, Chapter 11, fig:lsc-db-ruler (02-lsc-decibels.md).

Ratios of powers above and decibels below: the ratio r at 10 log r dB. 0.1 -> -10, 0.5 -> -3, 1 -> 0, 2 -> 3,
4 -> 6, 10 -> 10, 100 -> 20, 1000 -> 30.
"""
import math

from mhb.figlib import FULL, figure

RATIOS = [0.1, 0.5, 1, 2, 4, 10, 100, 1000]
DB = [10 * math.log10(r) for r in RATIOS]
assert [round(d) for d in DB] == [-10, -3, 0, 3, 6, 10, 20, 30]
assert abs(DB[3] - 3.0103) < 1e-4


@figure("s18-lsc-db-ruler", size=(FULL, 0.85), aspect="auto", alt="A double scale. Above the line, ratios of powers 0.1, 0.5, 1, 2, 4, 10, 100 and 1000. Below the line, the same marks in decibels: minus 10, minus 3, 0, 3, 6, 10, 20 and 30.")
def fig(c):
    c.path([(-11, 0), (31, 0)], color="ink", width=0.6)
    for r, d in zip(RATIOS, DB):
        c.tick((d, 0), length=5)
        c.label((d, 0), f"{r:g}", pos="above", size="scriptsize", gap=3.5)
        c.label((d, 0), f"{round(d)}", pos="below", size="scriptsize", color="accent", gap=3.5)
    c.text((31.5, 0.35), "ratio", pos="right", size="scriptsize")
    c.text((31.5, -0.35), "dB", pos="right", size="scriptsize", color="accent")
    c.view(-11.5, 36, -0.6, 0.6)
