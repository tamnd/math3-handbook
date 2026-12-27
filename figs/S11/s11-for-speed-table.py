"""S11, Chapter 11, fig:for-speed-table. The time t = d / v for a trip of d = 120 km at several speeds, computed with
exact fractions and checked by v t = 120. The last column, v = 0, has no time: 120 / 0 has no value."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

D = 120
VS = [120, 60, 40, 30, 20, 10, 1]


ALT = ("A table with two rows. The speeds v are 120, 60, 40, 30, 20, 10, 1 and 0. The times t under them are 1, 2, "
       "3, 4, 6, 12, 120, and the word none under the speed 0; that last column is tinted.")


@figure("s11-for-speed-table", alt=ALT)
def tikz(_canvas) -> str:
    ts = [Fraction(D, v) for v in VS]
    assert all(t * v == D for t, v in zip(ts, VS))
    rows = [["{speed $v$}"] + [num(v) for v in VS] + ["0"], ["{time $t$}"] + [num(t) for t in ts] + ["{none}"]]
    n = len(VS) + 1
    # the last column is wider, so that the words (also in vi, "không có") fit in the cell
    return table(0, 0, rows, [2.0] + [0.9] * (n - 1) + [1.55], rowh=0.6, shade={(0, n), (1, n)})
