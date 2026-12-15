"""S18, Chapter 3, fig:rexp-race (05-rexp-compare.md).

Two rows of 20 boxes: 2^100 = 32^20 is 20 factors 32, and 3^60 = 27^20 is 20 factors 27.
"""
from mhb.figlib import FULL, figure

assert 2 ** 100 == 32 ** 20 and 3 ** 60 == 27 ** 20 and 32 ** 20 > 27 ** 20
N = 20


@figure("s18-rexp-race", size=(FULL, 1.0), aspect="equal", alt="Two rows of twenty boxes. The upper row, labelled 2 to the 100, has the number 32 in every box. The lower row, labelled 3 to the 60, has 27 in every box.")
def race(c):
    for y, v, lab, col in ((1.2, 32, "2^{100}", "accent"), (0, 27, "3^{60}", "ink")):
        c.label((-0.15, y + 0.5), lab, pos="left", color=col)
        for k in range(N):
            c.polygon([(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)], color=col)
            c.label((k + 0.5, y + 0.5), str(v), pos="center", color=col, size="scriptsize")
