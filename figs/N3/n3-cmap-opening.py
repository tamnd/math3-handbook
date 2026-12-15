"""N3, Chapter 8, fig:cmap-opening.

The cobweb of x_(n+1) = cos x_n from x_0 = 0 on [0, 1]. The iterates are 0, 1, 0.5403, 0.8576, 0.6543, 0.7935, ...
and they jump to alternate sides of the fixed point p = 0.7390851. On [0, 1] the map cos is a contraction with the
constant sin 1 = 0.8415, so each step of the path is at most 0.8415 times the one before.

The method: the program computes the iterates, checks the first values and the fixed point, and checks that each
distance |x_(n+1) - x_n| is at most sin 1 times the one before.
"""

import math

from mhb.figlib import FULL, figure, style

P = 0.7390851332151607
assert abs(math.cos(P) - P) < 1e-15
XS = [0.0]
for _ in range(14):
    XS.append(math.cos(XS[-1]))
assert [round(x, 4) for x in XS[:6]] == [0.0, 1.0, 0.5403, 0.8576, 0.6543, 0.7935]
STEPS = [abs(y - x) for x, y in zip(XS, XS[1:])]
assert all(b <= math.sin(1) * a for a, b in zip(STEPS, STEPS[1:]))
ALT = ("Axes with x and y from 0 to 1. The graph of cos x falls from 1 to about 0.54, and it crosses the diagonal "
       "y = x near 0.74. A path of vertical and horizontal steps starts at the origin, goes up to 1, and then "
       "winds around the crossing point in a square spiral that closes in on it.")


@figure("n3-cmap-opening", size=(FULL * 0.6, 2.6), aspect="equal", alt=ALT)
def opening(c):
    c.axes(0, 1.1, 0, 1.1, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0.5, 1])
    c.segment((0, 0), (1.1, 1.1), color="muted", width=style.CONSTR)
    c.function(math.cos, 0, 1.1, color="ink", width=style.CURVE)
    pts = [(XS[0], 0.0)]
    for x, y in zip(XS, XS[1:]):
        pts += [(x, y), (y, y)]
    c.polyline(pts, color="accent", width=style.VECTOR)
    c.point((0, 0), color="accent", r=1.4)
    c.point((P, P), r=1.7)
    c.helper((P, P), (P, 0))
    c.label((P, 0), "p", pos="below", size="footnotesize", gap=2.6)
    c.label((1.1, math.cos(1.1)), r"\cos", pos="right", size="footnotesize")
    c.label((1.1, 1.1), "y = x", pos="right", size="footnotesize", color="muted")
