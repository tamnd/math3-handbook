"""P5, Chapter 11, fig:ratd-codebook. A random table of 16 answer words and a source word.

All bits come from numpy.random.default_rng(7). The program checks that exactly one row is closest to the source word.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

rng = np.random.default_rng(7)
TABLE = rng.integers(0, 2, size=(16, 12))
WORD = rng.integers(0, 2, size=12)
WRONG = (TABLE != WORD).sum(axis=1)
BEST = int(WRONG.argmin())
assert (WRONG == WRONG.min()).sum() == 1

ALT = ("At the top a row of 12 cells, the source word. Below it a table with 16 rows of 12 cells. A shaded cell is a one "
       "and a white cell is a zero. Row BEST has a thick frame. The numbers of wrong bits on the right are LIST for "
       "the rows 1 to 16.")
ALT = ALT.replace("LIST", ", ".join(map(str, WRONG[:-1])) + " and " + str(WRONG[-1])).replace("BEST", str(BEST + 1))


@figure("p5-ratd-codebook", size=(FULL, 3.3), alt=ALT)
def codebook(c):
    wide = 1.7

    def row(bits, y):
        for i, b in enumerate(bits):
            x = wide * i
            c.polygon([(x, y), (x + wide, y), (x + wide, y + 1), (x, y + 1)],
                      fill=tint("accent", 0.45) if b else "white", color="muted", width=0.4)

    end = 12 * wide
    row(WORD, 17)
    c.label((-0.3, 17.5), "x^n", pos="left", size="footnotesize", gap=3)
    for m, (bits, d) in enumerate(zip(TABLE, WRONG)):
        row(bits, 15 - m)
        c.label((-0.3, 15.5 - m), str(m + 1), pos="left", size="scriptsize", gap=3)
        c.label((end + 0.3, 15.5 - m), str(d), pos="right", size="scriptsize", gap=3,
                color="accent" if m == BEST else "ink")
    y = 15 - BEST
    c.polygon([(0, y), (end, y), (end, y + 1), (0, y + 1)], color="ink", width=1.5)
