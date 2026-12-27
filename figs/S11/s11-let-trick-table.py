"""S11, Chapter 1, fig:let-trick-table. The trick for several starting numbers, computed step by step."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

STARTS = [1, 4, 7, 10, 25, 100]


ALT = ("A table with the starting numbers 1, 4, 7, 10, 25 and 100 and one row for each step: double it, add 6, "
       "halve it, take away the start. For 100 the rows give 200, 206, 103 and 3. The last row is tinted and has 3 "
       "in every column.")


@figure("s11-let-trick-table", alt=ALT)
def tikz(_canvas) -> str:
    rows = [["{Start}"] + [num(s) for s in STARTS]]
    names = ["{Double it}", "{Add 6}", "{Halve it}", "{Take away the start}"]
    vals = [[2 * s for s in STARTS], [2 * s + 6 for s in STARTS], [Fraction(2 * s + 6, 2) for s in STARTS],
            [Fraction(2 * s + 6, 2) - s for s in STARTS]]
    for n, v in zip(names, vals):
        rows.append([n] + [num(t) for t in v])
    assert all(t == 3 for t in vals[-1])
    shade = {(4, j) for j in range(1, len(STARTS) + 1)}
    return table(0, 0, rows, [3.6] + [1.0] * len(STARTS), shade=shade)
