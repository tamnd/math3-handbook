"""G11, Chapter 5, fig:chcl-staircase. The staircase monomials of Fl_3 and Fl_4.

Column i of the staircase for n has n - i + 1 boxes, one for each exponent a_i = 0, ..., n - i. A staircase monomial
x_1^{a_1} ... x_n^{a_n} marks one box in each column. The program checks that the number of choices is n!, that the marked
monomials x_1^2 x_2 (n = 3) and x_1 x_2^2 x_3 (n = 4) obey a_i <= n - i, and it counts the monomials of each degree.
"""

import itertools
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

S = 0.44                                                     # half the side of a box; boxes sit on a grid of step 1
PANELS = ((3, (2, 1, 0), 0.0), (4, (1, 2, 1, 0), 5.5))       # n, marked exponents, left end of the panel


def staircase(n):
    return [a for a in itertools.product(*[range(n - i + 1) for i in range(1, n + 1)])]


for n, mark, _ in PANELS:
    assert len(staircase(n)) == math.factorial(n)
    assert all(mark[i - 1] <= n - i for i in range(1, n + 1))
DEG3 = [sum(1 for a in staircase(3) if sum(a) == d) for d in range(4)]
assert DEG3 == [1, 2, 2, 1]

ALT = ("Two staircases of boxes. The left one, for n = 3, has three columns of heights 3, 2 and 1, marked x 1, x 2 and x 3 below. "
       "The right one, for n = 4, has four columns of heights 4, 3, 2 and 1, marked x 1 to x 4. The rows are numbered by the "
       "exponent, from 0 at the bottom. In each column one box is dark: in the left staircase the boxes at heights 2, 1, 0, "
       "for x 1 squared times x 2, and in the right staircase the boxes at heights 1, 2, 1, 0, for x 1 times x 2 squared times x 3.")


@figure("g11-chcl-staircase", size=(FULL, 2.3), alt=ALT)
def stairs(a):
    for n, mark, x0 in PANELS:
        for i in range(1, n + 1):
            x = x0 + i - 1
            for h in range(n - i + 1):
                sq = [(x - S, h - S), (x + S, h - S), (x + S, h + S), (x - S, h + S)]
                on = mark[i - 1] == h
                a.path(sq, color="ink" if on else "muted", closed=True, fill="series1" if on else tint("muted", 0.85))
            a.label((x, -S), "x_{%d}" % i, pos="below", size="footnotesize", gap=3)
        for h in range(n):
            a.label((x0 - S, h), str(h), pos="left", color="muted", size="footnotesize", gap=3)
        a.label((x0 + (n - 1) / 2, n - 0.2), "n = %d" % n, pos="above", gap=3)
