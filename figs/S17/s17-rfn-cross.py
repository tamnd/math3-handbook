"""S17, Chapter 11, fig:rfn-cross (03-rfn-horizontal.md).

(2x^2 + x)/(x^2 + 1) = 2 + (x - 2)/(x^2 + 1); it meets y = 2 at (2, 2).
"""
from fractions import Fraction as F

from mhb.figlib import figure

f = lambda x: (2 * x * x + x) / (x * x + 1)
for x in range(-6, 7):
    x = F(x)
    assert f(x) == 2 + (x - 2) / (x * x + 1)
assert f(F(2)) == 2 and f(F(6)) > 2 and f(F(-6)) < 2


@figure("s17-rfn-cross", size=(4.0, 2.9), aspect="auto", alt="The graph of (2x^2 + x)/(x^2 + 1) with the dotted horizontal line y = 2. The graph dips below the x-axis between -1/2 and 0, rises, crosses the dotted line at (2, 2), stays a little above it, and comes back down towards it on the right. On the left it rises towards the line from below.")
def cross(a):
    a.axes(-10, 12, -0.6, 3, xticks=[-8, -4, 2, 4, 8], yticks=[1, 2], zero="")
    a.segment((-10, 2), (12, 2), dash="dotted")
    a.function(f, -10, 12, n=500, color="accent")
    a.point((2, 2), "(2, 2)", pos="below right", color="accent", size="footnotesize")
