"""S9, Chapter 6, fig:pct-opening. Two test scores out of different totals: Mai has 18 out of 25 and Leo has 34 out
of 50. As parts of 100 the scores are 72 out of 100 and 68 out of 100, shown as two 100-squares."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import hundred_grid

MAI, LEO = (18, 25), (34, 50)


@figure("s9-pct-opening", size=(FULL, 1.9), panels=2, alt="Two squares of 100 cells: the first has 72 cells shaded, for 18 out of 25; the second has 68 cells shaded, for 34 out of 50.")
def opening(a, b):
    for c, (k, n), who in ((a, MAI, "Mai"), (b, LEO, "Leo")):
        p = Fraction(k, n) * 100
        assert p.denominator == 1
        hundred_grid(c, int(p), cell=0.3)
        c.caption = f"{who}: {k} out of {n}, so {int(p)} out of 100"
