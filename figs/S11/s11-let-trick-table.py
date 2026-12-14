"""S11, Chapter 1, fig:let-trick-table. The trick for several starting numbers, computed step by step."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

STARTS = [1, 4, 7, 10, 25, 100]


def tikz() -> str:
    rows = [["{Start}"] + [num(s) for s in STARTS]]
    names = ["{Double it}", "{Add 6}", "{Halve it}", "{Take away the start}"]
    vals = [[2 * s for s in STARTS], [2 * s + 6 for s in STARTS], [Fraction(2 * s + 6, 2) for s in STARTS],
            [Fraction(2 * s + 6, 2) - s for s in STARTS]]
    for n, v in zip(names, vals):
        rows.append([n] + [num(t) for t in v])
    assert all(t == 3 for t in vals[-1])
    shade = {(4, j) for j in range(1, len(STARTS) + 1)}
    return table(0, 0, rows, [3.6] + [1.0] * len(STARTS), shade=shade)
