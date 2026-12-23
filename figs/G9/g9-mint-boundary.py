"""G9, Chapter 3, fig:mint-boundary. A disc with two holes and the preimage of Z in it.

The three arcs are cubic Bezier curves that meet the boundary circles at right angles. One joins two points of the outer
circle, one the outer circle and the right hole, and one the two holes. The program checks that the arcs are disjoint, stay
in W, and have 3, 1 and 2 end points on the three circles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CIRCLES = [((0.0, 0.0), 1.0, -1), ((-0.42, -0.02), 0.21, 1), ((0.40, -0.10), 0.25, 1)]


def on(k, deg):
    """A point of the circle k and the direction from it into W."""
    (x, y), r, sign = CIRCLES[k]
    d = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
    return np.array([x, y]) + r * d, sign * d


def arc(a, b, pull):
    (p, u), (q, v) = on(*a), on(*b)
    t = np.linspace(0, 1, 81)[:, None]
    return (1 - t) ** 3 * p + 3 * t * (1 - t) ** 2 * (p + pull * u) + 3 * t * t * (1 - t) * (q + pull * v) + t ** 3 * q


ARCS = [arc((0, 62), (0, 128), 0.55), arc((0, -48), (2, -100), 0.38), arc((1, -20), (2, 150), 0.2)]
for i, w in enumerate(ARCS):
    for (x, y), r, sign in CIRCLES:
        assert (sign * (np.hypot(w[1:-1, 0] - x, w[1:-1, 1] - y) - r) > 0).all()
    for v in ARCS[:i]:
        assert np.linalg.norm(w[:, None] - v[None], axis=2).min() > 0.1
ENDS = [p for w in ARCS for p in (w[0], w[-1])]
COUNT = [sum(abs(math.hypot(p[0] - x, p[1] - y) - r) < 1e-9 for p in ENDS) for (x, y), r, _ in CIRCLES]
assert COUNT == [3, 1, 2]

ALT = ("A shaded disc with two holes. One curve joins two points of the outer circle, one joins the outer circle to the right "
       "hole, and one joins the two holes. All six end points are marked.")


@figure("g9-mint-boundary", size=(FULL * 0.75, 2.4), alt=ALT)
def boundary(ax):
    ax.view(-1.35, 1.35, -1.06, 1.06)
    circle = lambda c, r: [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)[:-1]]
    ax.region(circle(*CIRCLES[0][:2]), color="series2", k=0.88)
    for c, r, sign in CIRCLES:
        ax.circle(c, r, color="series2", width=1.3, **({"fill": "white"} if sign > 0 else {}))
    for w in ARCS:
        ax.path(w, color="series1", width=1.5)
    for p in ENDS:
        ax.point(p, color="ink", r=2.0)
    ax.label((-0.35, -0.62), "W", pos="center", color="series2")
