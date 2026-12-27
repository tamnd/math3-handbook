"""S11, Chapter 12, fig:how-param-table. The solutions of ax = 6 for a = -3 to 3, and of (k - 2)x = k - 2 for k = 0 to 4. The column with
a = 0 and the column with k = 2 are the special cases."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402


def solve(a, b):
    a, b = Fraction(a), Fraction(b)
    if a != 0:
        return num(b / a)
    return "{every}" if b == 0 else "{none}"


ALT = ("Two tables. For a x equals 6 and a from minus 3 to 3, the row of x reads minus 2, minus 3, minus 6, none, "
       "6, 3, 2, and the column of a equal to 0 has a frame. For k minus 2, times x, equals k minus 2 and k from 0 "
       "to 4, the row of x reads 1, 1, every, 1, 1, and the column of k equal to 2 has a frame.")


@figure("s11-how-param-table", alt=ALT)
def tikz(_canvas) -> str:
    A = [-3, -2, -1, 0, 1, 2, 3]
    r1 = [["a"] + [num(a) for a in A], ["x"] + [solve(a, 6) for a in A]]
    K = [0, 1, 2, 3, 4]
    r2 = [["k"] + [num(k) for k in K], ["k - 2"] + [num(k - 2) for k in K], ["x"] + [solve(k - 2, k - 2) for k in K]]
    assert solve(0, 6) == "{none}" and solve(0, 0) == "{every}"
    # the special columns are wider, so that the words (also in vi, "không có" and "mọi số") fit in the frame
    out = table(0, 0, r1, [1.0] + [1.55 if a == 0 else 0.95 for a in A], mark={(0, 4), (1, 4)})
    out += text(0, 0.35, "$ax = 6$", anchor="west")
    y = -1.9
    out += table(0, y, r2, [1.0] + [1.55 if k == 2 else 0.95 for k in K], mark={(0, 3), (1, 3), (2, 3)})
    out += text(0, y + 0.35, "$(k - 2)x = k - 2$", anchor="west")
    return out
