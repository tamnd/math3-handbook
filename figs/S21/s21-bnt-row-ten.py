"""S21, Chapter 5, fig:bnt-row-ten (03-bnt-terms.md).

The binomial coefficients of row 10 as bars, from C(10,0) = 1 up to C(10,5) = 252 and down again. The bars add up
to 2^10 = 1024.
"""
from math import comb

from mhb.figlib import WIDE, figure

row = [comb(10, k) for k in range(11)]
assert max(row) == row[5] == 252 and sum(row) == 1024


@figure("s21-bnt-row-ten", size=(WIDE, 2.4), aspect="auto", alt="A bar chart with eleven bars over k = 0 to 10. The heights are 1, 10, 45, 120, 210, 252, 210, 120, 45, 10 and 1. The bars rise to the middle bar at k = 5 and fall again, and the left half is the mirror image of the right half.")
def bars(c):
    s = 1 / 100
    for k, v in enumerate(row):
        c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, v * s), (k - 0.35, v * s)], color="accent",
                 k=0.6 if k == 5 else 0.8, edge="ink")
        c.label((k, v * s), str(v), pos="above", size="small")
        c.label((k, 0), str(k), pos="below", size="small")
    c.segment((-0.6, 0), (10.6, 0), color="ink")
    c.label((11.0, 0), "k", pos="right", size="small")
