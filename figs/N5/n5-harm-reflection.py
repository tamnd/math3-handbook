"""N5, Chapter 8, fig:harm-reflection.

A region U symmetric about the real axis, with boundary r(phi) = 1 + 0.2 cos 2 phi + 0.15 cos 3 phi in polar form,
its upper part U+ and lower part U-, the segment I = U cap R, a point z in U+ and its mirror point.

The method: the program checks that the boundary is symmetric (r(-phi) = r(phi)), that r > 0, so that I is the one
segment [-r(pi), r(0)], and that the marked point lies in U+.
"""

import math

from mhb.figlib import HALF, figure


def rad(p):
    return 1 + 0.2 * math.cos(2 * p) + 0.15 * math.cos(3 * p)


PS = [math.pi * k / 200 for k in range(201)]
assert all(abs(rad(-p) - rad(p)) < 1e-15 and rad(p) > 0.5 for p in PS)
UP = [(rad(p) * math.cos(p), rad(p) * math.sin(p)) for p in PS]
DOWN = [(x, -y) for x, y in UP]
I0, I1 = -rad(math.pi), rad(0)
Z = (0.35, 0.5)
assert math.hypot(*Z) < rad(math.atan2(Z[1], Z[0])) and Z[1] > 0
ALT = ("A rounded region cut in two by the horizontal axis. The upper half is tinted in one colour and labelled U "
       "plus, the lower half in another colour and labelled U minus. The part of the axis inside the region is "
       "thick and labelled I. A point z in the upper half and its mirror point z bar in the lower half are marked.")


@figure("n5-harm-reflection", size=(HALF, 2.2), aspect="equal", alt=ALT)
def reflection(a):
    a.view(-1.25, 1.65, -1.25, 1.25)
    a.region(UP, color="series1", k=0.8)
    a.region(DOWN, color="series2", k=0.8)
    a.curve(UP, color="ink", width=0.6)
    a.curve(DOWN, color="ink", width=0.6)
    a.segment((-1.2, 0), (1.6, 0), color="muted", width=0.4)
    a.segment((I0, 0), (I1, 0), color="ink", width=1.8)
    a.label((0.75, 0), "I", pos="above", size="scriptsize")
    a.point(Z, "z", pos="right")
    a.point((Z[0], -Z[1]), r"\bar z", pos="right")
    a.segment(Z, (Z[0], -Z[1]), color="muted", width=0.4, dash="dashed")
    a.label((-0.5, 0.55), "U^+", size="scriptsize")
    a.label((-0.5, -0.55), "U^-", size="scriptsize")
