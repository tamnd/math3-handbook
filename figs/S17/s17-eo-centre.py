"""S17, Chapter 3, fig:eo-centre (05-eo-other-centres.md).

y = x^3 - 6x^2 + 9x - 4 with the centre (2, -2) and the pair (0, -4), (4, 0).
"""
from mhb.figlib import WIDE, figure

f = lambda x: x ** 3 - 6 * x * x + 9 * x - 4
assert f(2) == -2 and f(0) == -4 and f(4) == 0 and all(f(2 - t) + f(2 + t) == -4 for t in [0.5, 1, 1.5, 2])


@figure("s17-eo-centre", size=(WIDE, 2.6), aspect="auto", alt="An S-shaped cubic curve with its centre (2, -2) marked; the points (0, -4) and (4, 0) on the curve are joined by a dotted segment whose midpoint is the centre.")
def centre(a):
    a.axes(-0.8, 4.8, -5, 1.5, xticks=[1, 2, 3, 4], yticks=[-4, -3, -2, -1, 1])
    a.function(f, -0.08, 4.08, color="ink")
    a.segment((0, -4), (4, 0), color="muted", dash="dotted")
    a.point((2, -2), "(2, -2)", pos="right", color="accent", size="footnotesize")
    a.point((0, -4), "(0, -4)", pos="right", color="accent", size="footnotesize")
    a.point((4, 0), "(4, 0)", pos="above left", color="accent", size="footnotesize")
