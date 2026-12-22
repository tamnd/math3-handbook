"""C6, Chapter 5, fig:ztrf-triangle. The coefficients of the stable recursions of order 2.

The recursion y[n] = a1 y[n-1] + a2 y[n-2] + x[n] is stable for |a2| < 1 and |a1| < 1 - a2. The program checks this
against the roots of z^2 - a1 z - a2 at the points that the figure shows and on a grid."""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.style import tint

from _ltis import Ax
from _ztrf import cross, roots

DOTS = [(0.0, 0.55), (0.6, 0.15), (-0.7, 0.1), (0.35, -0.35), (-0.9, -0.55), (1.3, -0.7), (0.0, -0.85), (-1.6, -0.75)]
CROSSES = [(0.9, 0.4), (-0.8, 0.6), (1.6, -0.35), (-1.9, -0.5), (0.7, 0.9), (-1.7, 0.4), (2.3, -0.8)]


def stable(a1, a2):
    return max(abs(roots([a1, a2]))) < 1


def inside(a1, a2):
    return abs(a2) < 1 and abs(a1) < 1 - a2


assert all(stable(*p) and inside(*p) for p in DOTS) and not any(stable(*p) or inside(*p) for p in CROSSES)
grid = [(a, b) for a in np.linspace(-2.47, 2.47, 61) for b in np.linspace(-1.23, 1.23, 41)]
assert all(stable(*p) == inside(*p) for p in grid)
for a1, a2 in DOTS + CROSSES:
    assert (abs(roots([a1, a2])[0].imag) > 0) == (a1 * a1 + 4 * a2 < 0)

ALT = ("The plane of the coefficients. A gray triangle has the corners (-2, -1), (2, -1) and (0, 1). A dashed parabola "
       "opens downward from the origin and touches the two slanted sides at the lower corners. All dots are in the "
       "triangle and all crosses are outside it.")


@figure("c6-ztrf-triangle", size=(3.71, 2.05), aspect="equal", alt=ALT)
def triangle(c):
    k = 0.72
    ax = Ax(c, (-2.45, 2.45), (-1.2, 1.2), 4.9 * k, 2.4 * k, xticks=[(-2, "-2"), (-1, "-1"), (1, "1"), (2, "2")],
            yticks=[(-1, ""), (1, "")], xlabel="a_1", ylabel="a_2", over=0.1)
    c.path([ax(-2, -1), ax(2, -1), ax(0, 1)], closed=True, color=None, fill=tint("muted", 0.75), layer=0)
    c.path([ax(-2, -1), ax(2, -1), ax(0, 1)], closed=True, color="muted", width=0.6)
    c.label(ax(0.05, 1), "1", pos="right", size="scriptsize")
    c.label(ax(0, -1), "-1", pos="below left", size="scriptsize")
    ax.curve([(t, -t * t / 4) for t in np.linspace(-2.15, 2.15, 87)], color="ink", width=0.8, dash="dashed")
    for p in DOTS:
        c.point(ax(*p), color="accent", r=1.8)
    for p in CROSSES:
        cross(c, ax(*p))
