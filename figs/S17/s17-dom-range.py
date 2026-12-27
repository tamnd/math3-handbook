"""S17, Chapter 1, fig:dom-range (05-dom-range.md).

(a) f(x) = (x - 2)^2 + 1 on [0, 5]; the range [1, 10] marked on the y-axis; the vertex (2, 1) and the ends (0, 5),
(5, 10). (b) f(x) = x/(x^2 + 1) on [-6, 6] with the dashed lines y = +-1/2 touched at x = +-1.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

f = lambda x: (x - 2) ** 2 + 1
assert f(0) == 5 and f(5) == 10 and f(2) == 1
g = lambda x: x / (x * x + 1)
assert g(Q(1)) == Q(1, 2) and g(Q(-1)) == Q(-1, 2)
assert all(abs(g(k / 10)) <= 0.5 for k in range(-60, 61))


@figure("s17-dom-range", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt="Left: a piece of an upward parabola from (0, 5) down to (2, 1) and up to (5, 10); a thick segment on the y-axis from 1 to 10. Right: a wave that falls from near 0 on the left to a bottom at (-1, -0.5), rises through the origin to a top at (1, 0.5) and then falls slowly, between two dashed horizontal lines.")
def rng(a, b):
    a.axes(-1, 6, -1, 11, xticks=[1, 2, 3, 4, 5], yticks=[1, 5, 10], grid=True)
    a.function(f, 0, 5, color="ink")
    a.segment((0, 1), (0, 10), color="accent", width=2.2)
    for x in (0, 2, 5):
        a.point((x, f(x)), color="ink")
        a.segment((0, f(x)), (x, f(x)), color="muted", dash="dashed")
    a.caption = "range $[1, 10]$"
    b.axes(-6, 6, -1, 1, xticks=[-4, -1, 1, 4], yticks=[-0.5, 0.5], yticklabels=["", ""])
    b.label((6, 0.5), r"y = \tfrac12", pos="above left", size="footnotesize", color="muted")
    b.label((6, -0.5), r"y = -\tfrac12", pos="below left", size="footnotesize", color="muted")
    b.segment((-6, 0.5), (6, 0.5), color="muted", dash="dashed")
    b.segment((-6, -0.5), (6, -0.5), color="muted", dash="dashed")
    b.function(g, -6, 6, color="ink")
    b.point((1, 0.5), color="accent")
    b.point((-1, -0.5), color="accent")
    b.segment((0, -0.5), (0, 0.5), color="accent", width=2.2)
    b.caption = r"range $[-\frac12, \frac12]$"
