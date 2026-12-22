"""C6, Chapter 5, fig:ztrf-regions. A signal to the right, a signal to the left, and their sum, with the regions where
the z-transforms converge.

Both signals have a z-transform of the form 1/(1 - p/z): p = 0.7 for |z| > 0.7 and p = 1.5 for |z| < 1.5. The program
checks both sums at a point of the annulus, and that the terms of each series do not tend to 0 outside its region."""

import cmath

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint

from _ltis import Ax
from _ztrf import cross, disc, ring

P, Q = 0.7, 1.5


def right(n):
    return P**n if n >= 0 else 0.0


def left(n):
    return -(Q**n) if n < 0 else 0.0


z = 1.1 * cmath.exp(0.8j)
assert abs(sum(right(n) * z**-n for n in range(200)) - 1 / (1 - P / z)) < 1e-12
assert abs(sum(left(n) * z**-n for n in range(-200, 0)) - 1 / (1 - Q / z)) < 1e-12
assert right(300) * 0.69**-300 > 50 and -left(-300) * 1.52**300 > 50

ALT = ("Three signals above and three regions below. The first signal falls from 1 to the right, and its region is "
       "everything outside a circle of radius 0.7. The second is negative and dies out to the left, and its region is "
       "the disc of radius 1.5. The sum has both parts, and its region is the ring between the two circles.")


@figure("c6-ztrf-regions", size=(FULL, 2.9), panels=3, aspect="equal", alt=ALT)
def regions(cs):
    w = 1.5
    sig = [right, left, lambda n: right(n) + left(n)]
    for i, c in enumerate(cs):
        c.view(-0.12, 1.75, -0.12, 2.62)
        ax = Ax(c, (-7, 9), (-1.1, 1.1), w, 0.8, low=1.68, xticks=[(-5, "" if i else "-5"), (5, "5" if i != 1 else "")],
                yticks=[(1, "")], xlabel="n", over=0.08, bare=False)
        ax.stems([(n, sig[i](n)) for n in range(-7, 9)], color="accent", r=1.2)
        ax.c.label(ax(0, 1), "1", pos="left", size="scriptsize")
        lo, hi = -2.0, 2.0
        box = Ax(c, (lo, hi), (lo, hi), w, w, over=0.06, xlabel="", bare=False)
        gray = tint("muted", 0.72)
        if i == 0:
            c.path([box(lo, lo), box(hi, lo), box(hi, hi), box(lo, hi)], color=None, closed=True, fill=gray, layer=0)
        if i:
            disc(box, Q, gray=0.72)
            ring(box, Q, color="accent", width=0.8)
        if i != 1:
            disc(box, P, gray=1.0)
            ring(box, P, color="accent", width=0.8)
        ring(box, 1.0, color="ink", width=0.6, dash="dashed")
        if i != 1:
            cross(c, box(P, 0))
            c.label(box(P, 0), "0.7", pos="below left", size="scriptsize", gap=3)
        if i:
            cross(c, box(Q, 0))
            c.label(box(Q, 0), "1.5", pos="below right", size="scriptsize", gap=3)
        c.caption = ["$|z| > 0.7$", "$|z| < 1.5$", "$0.7 < |z| < 1.5$"][i]
