"""N1, Chapter 1, fig:reals-rational-between. A rational between two reals, with the grid of step 1/n.

x = 0.41, y = 0.58, n = 6 since 1/6 < 0.17; m = floor(6 x) + 1 = 3, and m/n = 1/2 lies between x and y. The
method: the program runs the steps of the proof of the density theorem with exact fractions and checks the result.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

X, Y = Fraction(41, 100), Fraction(58, 100)
N = next(n for n in range(1, 100) if Fraction(1, n) < Y - X)
M = math.floor(N * X) + 1
assert N == 6 and M == 3 and X < Fraction(M, N) < Y
S = 8.0

ALT = ("A number line from 0 to 1 with ticks at the multiples of 1/6. The points x = 0.41 and y = 0.58 are marked, "
       "and the stretch between them is shaded. The grid point 3/6 = 1/2 lies inside the shaded stretch and is "
       "drawn in colour.")


@figure("n1-rational-between", size=(FULL, 1.05), alt=ALT)
def rational_between(c):
    c.region([(float(X) * S, -0.16), (float(Y) * S, -0.16), (float(Y) * S, 0.16), (float(X) * S, 0.16)],
             color="accent", k=0.85)
    c.path([(-0.3, 0), (S + 0.3, 0)], color="ink", width=style.AXIS, arrow="<->")
    for k in range(N + 1):
        c.tick((k * S / N, 0), (0, 1), length=4.0)
        lab = "0" if k == 0 else ("1" if k == N else rf"\tfrac{{{k}}}{{{N}}}")
        c.label((k * S / N, 0), lab, pos="below", size="footnotesize", gap=3)
    c.point((float(X) * S, 0), "x", pos="above", r=1.8)
    c.point((float(Y) * S, 0), "y", pos="above", r=1.8)
    c.point((M * S / N, 0), r"\tfrac{m}{n} = \tfrac{1}{2}", pos="above", color="accent", r=2.2)
    c.brace((S / N, -0.55), (0, -0.55), r"\tfrac{1}{n}", size="footnotesize")
