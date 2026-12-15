"""T1, Chapter 9, fig:dio-rational-circle. The line through (-1, 0) with slope t meets the unit circle again at a
rational point.

For t = 1/2 the second point is ((1 - t^2)/(1 + t^2), 2t/(1 + t^2)) = (3/5, 4/5). The program checks this with
exact fractions.
"""

from fractions import Fraction as F

from mhb.figlib import HALF, figure

T = F(1, 2)
X, Y = (1 - T * T) / (1 + T * T), 2 * T / (1 + T * T)
assert (X, Y) == (F(3, 5), F(4, 5)) and X * X + Y * Y == 1

ALT = ("The unit circle with the point (-1, 0) marked. A line through (-1, 0) with slope t = 1/2 crosses the "
       "y-axis at (0, t) and meets the circle again at the point (3/5, 4/5).")


@figure("t1-dio-rational-circle", size=(HALF + 0.4, 2.7), aspect="equal", alt=ALT)
def plot(c):
    c.axes(-1.3, 1.35, -1.25, 1.25, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.05, grid=False)
    c.circle((0, 0), 1, color="ink")
    c.segment((-1.25, -0.125), (1.3, 1.15), color="accent")
    c.point((-1, 0), label="(-1, 0)", pos="below left", size="scriptsize")
    c.point((0, 0.5), label="(0, t)", pos="above left", size="scriptsize")
    c.point((float(X), float(Y)), color="accent", label=r"\left(\tfrac35, \tfrac45\right)", pos="right",
            size="scriptsize")
