"""P3, Chapter 6, fig:chf-polya. The convex characteristic function exp(-|t|) as a mixture of triangles.

The triangle function (1 - |t|/s)_+ is the characteristic function of a law for each s > 0. The panel draws it for
s = 0.5, 1, 2 and 4 (thin), and exp(-|t|) (thick), which is the mixture int_0^infty (1 - |t|/s)_+ s exp(-s) ds of
the triangles with the weight s exp(-s). The program checks the mixture at t = 0.5, 1 and 2 by the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure


def tri(s, t):
    return max(0.0, 1 - abs(t) / s)


def mix(t, m=200000, top=60.0):
    h = top / m
    return sum(tri(h * (j + 0.5), t) * h * (j + 0.5) * math.exp(-h * (j + 0.5)) for j in range(m)) * h


assert all(abs(mix(t) - math.exp(-t)) < 1e-6 for t in (0.5, 1, 2))

ALT = ("One panel over t from -4.5 to 4.5. Four thin tents with the top 1 at t = 0 and the half widths 0.5, 1, 2 "
       "and 4, and a thick peaked curve exp(-|t|) between them that is convex on each side.")


@figure("p3-chf-polya", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def polya(c):
    c.axes(-4.5, 4.5, 0, 1.05, xlabel="t", ylabel="", xticks=[-4, -2, -1, 0, 1, 2, 4], yticks=[0.5, 1],
           origin=(-4.5, 0), over=0.3)
    for s in (0.5, 1, 2, 4):
        c.path([(-4.5, 0), (-s, 0), (0, 1), (s, 0), (4.5, 0)], color="series1", width=0.5)
    c.function(lambda t: math.exp(-abs(t)), -4.5, 4.5, n=401, color="series2", width=1.2)
    c.label((-2.4, 0.09), r"e^{-\lvert t \rvert}", pos="above", size="footnotesize", color="series2")
