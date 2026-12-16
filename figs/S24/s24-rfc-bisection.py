"""S24, Chapter 12, fig:rfc-bisection (02-rfc-equations.md).

The bisection method for x e^x = 1, that is, for the zero of f(x) = x e^x - 1 on [0, 1]. f(0) = -1 < 0 and
f(1) = e - 1 > 0. The midpoints 0.5, 0.75, 0.625, 0.5625 give the intervals [0, 1], [0.5, 1], [0.5, 0.75],
[0.5, 0.625] and [0.5625, 0.625], each half of the one before, all holding the zero 0.567.
"""
import math

from mhb.figlib import WIDE, figure

g = lambda x: x * math.exp(x) - 1
lo, hi, KEPT = 0.0, 1.0, [(0.0, 1.0)]
for _ in range(4):
    m = (lo + hi) / 2
    if g(m) < 0:
        lo = m
    else:
        hi = m
    KEPT.append((lo, hi))
assert KEPT == [(0, 1), (0.5, 1), (0.5, 0.75), (0.5, 0.625), (0.5625, 0.625)]
R = 0.5671432904
assert abs(g(R)) < 1e-9 and all(a < R < b for a, b in KEPT)

ALT = ("Above: the graph of y = x e to the x minus 1 for x from 0 to 1, rising from -1 to 1.72 and crossing the "
       "x-axis near 0.567. Below it, five thick bars one under the other: from 0 to 1, from 0.5 to 1, from 0.5 to "
       "0.75, from 0.5 to 0.625 and from 0.5625 to 0.625. A dashed vertical line at 0.567 passes through all of them.")


@figure("s24-rfc-bisection", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def bisection(c):
    c.axes(0, 1.1, -1, 1.8, xticks=[1], yticks=[-1, 1], over=0.08, zero="")
    c.function(g, 0, 1.08)
    c.point((0, -1), color="ink", r=1.4)
    c.point((1, math.e - 1), color="ink", r=1.4)
    for k, (a, b) in enumerate(KEPT):
        y = -1.45 - 0.3 * k
        c.segment((a, y), (b, y), color="ink", width=2.2)
        c.label((b, y), f"{k}", pos="right", size="scriptsize", color="muted")
    c.segment((R, 0.1), (R, -2.75), color="muted", dash="dashed")
    c.point((R, 0), color="accent", r=1.6)
