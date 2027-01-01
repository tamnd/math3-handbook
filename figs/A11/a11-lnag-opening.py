"""A11, Chapter 2, fig:lnag-opening. The two orbits of SL_2 on the plane, drawn over the real numbers.

The program checks three facts of the picture. Each matrix g that it uses has det g = 1. For v = (1, 0) and any
w != 0 it builds g in SL_2 with g v = w, so the nonzero vectors form one orbit. The points diag(t, 1/t) v = (t, 0)
lie in that orbit for every t != 0 and tend to the origin, so the orbit is not closed and its closure adds 0.
"""

import math

from mhb.figlib import FILL, FULL, figure, tint


def apply(g, v):
    return (g[0][0] * v[0] + g[0][1] * v[1], g[1][0] * v[0] + g[1][1] * v[1])


def det(g):
    return g[0][0] * g[1][1] - g[0][1] * g[1][0]


def carry(w):
    """A matrix of SL_2 that sends (1, 0) to w != 0."""
    a, c = w
    if abs(a) > abs(c):
        return ((a, 0.0), (c, 1 / a))
    return ((a, -1 / c), (c, 0.0))


for w in [(2.0, 1.0), (-0.5, 1.5), (0.0, -1.0), (1.2, 0.0)]:
    g = carry(w)
    assert math.isclose(det(g), 1.0)
    assert all(math.isclose(x, y) for x, y in zip(apply(g, (1.0, 0.0)), w))

TS = [1.5, 1.0, 0.5, 0.25]
for t in TS:
    d = ((t, 0.0), (0.0, 1 / t))
    assert math.isclose(det(d), 1.0) and apply(d, (1.0, 0.0)) == (t, 0.0)

ALT = ("A square piece of the plane, shaded: the orbit of the nonzero vectors. The origin is a black dot, labelled "
       "with the set containing 0: the closed orbit. Four coloured dots on the positive x-axis, at 1.5, 1, 0.5 "
       "and 0.25, show the vectors diag(t, 1/t) e_1, the one at 1 labelled e_1; an arrow under them "
       "points to the origin.")

R = 2.0


@figure("a11-lnag-opening", size=(FULL * 0.6, 2.2), alt=ALT)
def opening(c):
    c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], fill=tint("accent", 0.85), color=None, layer=FILL)
    c.helper((-R, 0), (R, 0))
    c.helper((0, -R), (0, R))
    for t in TS:
        c.point((t, 0.0), r=1.8, color="accent")
    c.arrow((1.5, -0.35), (0.25, -0.35), width=0.7)
    c.label((0.9, -0.35), r"\operatorname{diag}(t, t^{-1})\, e_1", pos="below", size="footnotesize")
    c.point((0, 0), r=2.2)
    c.label((0, 0), r"\{0\}", pos="above left", gap=4, halo=True)
    c.label((-1.0, 1.3), r"k^2 \setminus \{0\}", pos="center", halo=True)
    c.label((1.0, 0.0), r"e_1", pos="above", color="accent", gap=4)
