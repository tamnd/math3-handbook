"""S9, Chapter 6, fig:pct-fractions. Three benchmark fractions as percents: a half is 50 cells, a quarter is 25
cells and a tenth is 10 cells of the 100-square."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import hundred_grid

F = Fraction


@figure("s9-pct-fractions", size=(FULL, 1.6), panels=3, alt="Three squares of 100 cells: 50 cells shaded for one half, 25 for one quarter and 10 for one tenth.")
def fractions(a, b, c):
    for cv, q in ((a, F(1, 2)), (b, F(1, 4)), (c, F(1, 10))):
        n = q * 100
        assert n.denominator == 1
        hundred_grid(cv, int(n), cell=0.26)
        cv.caption = f"$\\tfrac{{1}}{{{q.denominator}}} = {int(n)}\\,\\%$"
