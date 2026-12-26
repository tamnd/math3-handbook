"""N23, Chapter 1, fig:gmfn-chords. The two lines that enclose ln Gamma on [2, 3].

ln Gamma is convex, with the values 0, 0, ln 2 at x = 1, 2, 3. On [2, 3] it is above the line through the points at 1 and
2, which has the slope ln 1 = 0, and below the line through the points at 2 and 3, which has the slope ln 2. The program
checks the two inequalities on a grid, and the values 0, 0.2169 and 0.2773 at x = 2.4.
"""

import math

from mhb.figlib import FULL, figure

L2 = math.log(2)
X = 2.4

assert abs(math.lgamma(1)) < 1e-15 and abs(math.lgamma(2)) < 1e-15 and abs(math.lgamma(3) - L2) < 1e-15
assert all(0 < math.lgamma(2 + _i / 100) < (_i / 100) * L2 for _i in range(1, 100))
assert abs(math.lgamma(X) - 0.2169) < 5e-5 and abs((X - 2) * L2 - 0.2773) < 5e-5

ALT = ("The graph of the logarithm of the gamma function between 1 and 3, drawn thick. A horizontal line at the height 0 "
       "goes through its points at 1 and 2. A second line with the slope ln 2 goes through its points at 2 and 3. "
       "Between 2 and 3 the curve is above the first line and below the second one. A vertical dashed segment at "
       "x = 2.4 cuts the first line, the curve and the second line in this order.")


@figure("n23-gmfn-chords", size=(FULL * 0.72, 2.2), aspect="auto", alt=ALT)
def chords(c):
    c.axes(0.8, 3.15, -0.25, 0.8, ylabel="", xticks=[1, 2, X, 3], xticklabels=["1", "2", "2.4", "3"], yticks=[0, L2],
           yticklabels=["0", r"\ln 2"], over=0.08, zero="", origin=(0.8, -0.25))
    c.region([(2, 0), (3, 0), (3, L2)], color="series2", k=0.88)
    c.segment((0.86, 0), (3.1, 0), color="series2", width=0.9)
    c.segment((1.7, -0.3 * L2), (3.1, 1.1 * L2), color="series2", width=0.9)
    c.function(math.lgamma, 1, 3, n=200, color="series1", width=1.8)
    c.helper((X, -0.25), (X, (X - 2) * L2))
    c.points([(X, 0), (X, math.lgamma(X)), (X, (X - 2) * L2)], color="ink", r=1.4)
    c.points([(1, 0), (2, 0), (3, L2)], color="series1", r=2.0)
    c.label((1.4, math.lgamma(1.4)), r"\ln \Gamma", pos="below", size="footnotesize", color="series1", gap=3)
    c.label((2.72, 0), r"\text{slope } 0", pos="below", size="scriptsize", color="series2", gap=3)
    c.label((2.62, 0.62 * L2), r"\text{slope } \ln 2", pos="above left", size="scriptsize", color="series2", gap=3)
