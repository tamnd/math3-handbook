"""N3, Chapter 11, fig:bder-remainder.

The remainder r(h) = sin(1 + h) - sin 1 - h cos 1 of the sine at a = 1, for h in [-1, 1], with the cones |y| <= eps |h|
for eps = 0.4 and 0.2. The remainder leaves the wider cone only for h > 0.85 and the narrower one only for h > 0.44
and h < -0.55. Each cone, however narrow, contains the graph near h = 0: this is
r(h) = o(|h|).

The method: the program finds by bisection the first |h| where |r(h)| = eps |h| on each side.
"""

import math

from mhb.figlib import FULL, figure


def r(h):
    return math.sin(1 + h) - math.sin(1) - h * math.cos(1)


def leave(eps, sgn):
    lo, hi = 1e-6, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if abs(r(sgn * mid)) < eps * mid:
            lo = mid
        else:
            hi = mid
    return lo


EXIT = {(e, s): leave(e, s) for e in (0.4, 0.2) for s in (1, -1)}
assert abs(EXIT[(0.2, -1)] - 0.55) < 0.01 and abs(EXIT[(0.2, 1)] - 0.44) < 0.01
assert abs(EXIT[(0.4, 1)] - 0.85) < 0.01 and EXIT[(0.4, -1)] > 0.99
H = [-1 + 2 * i / 400 for i in range(401)]
ALT = ("Axes with h from -1 to 1. A curve through the origin, tangent to the axis there, bends downward on both "
       "sides. Two shaded double cones open from the origin, a wide one with slopes plus and minus 0.4 and a "
       "narrow one with slopes plus and minus 0.2. The curve stays inside both cones near the origin.")


@figure("n3-bder-remainder", size=(FULL * 0.6, 2.0), aspect="auto", alt=ALT)
def remainder(c):
    c.view(-1.2, 1.55, -0.5, 0.48)
    for sg in (1, -1):
        c.region([(0, 0), (sg, 0.4), (sg, 0.2)], color="accent", k=0.92)
        c.region([(0, 0), (sg, -0.4), (sg, -0.2)], color="accent", k=0.92)
        c.region([(0, 0), (sg, 0.2), (sg, -0.2)], color="accent", k=0.8)
    c.axes(-1, 1, -0.45, 0.42, xlabel="h", ylabel="", xticks=[-1, -0.5, 0.5], yticks=[-0.4, -0.2, 0.2, 0.4],
           xticklabels=["-1", "", "0.5"], over=0.12)
    # The curve crosses the place under the tick -0.5, so its label sits to the left (a halo shows on the cones).
    c.label((-0.5, 0), "-0.5", pos="below left", size="footnotesize", gap=1.5)
    c.curve([(h, r(h)) for h in H], color="ink", width=1.0)
    c.label((1.0, 0.4), r"\varepsilon = 0.4", pos="right", size="scriptsize")
    c.label((1.0, 0.2), r"\varepsilon = 0.2", pos="right", size="scriptsize")
    c.label((-0.75, r(-0.75)), r"r(h)", pos="below", size="scriptsize")
