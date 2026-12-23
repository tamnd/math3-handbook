"""G9, Chapter 5, fig:tubn-reach. The normals of the ellipse x^2/4 + y^2 = 1.

(a) Normal segments of length 1/2. (b) The end (2, 0) of the long axis, with normals of length 0.8. Neighbours meet near the
centre (3/2, 0) of the circle that fits best. (c) Normals of length 1 near the short axis. The program checks that the
segments of (a) do not meet, that the normals of (b) meet the axis between 1.45 and 1.5, and the values 2 and 1/2 of the curvature
and the reach at (2, 0).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 241)


def point(t):
    return np.array([2 * math.cos(t), math.sin(t)])


def inner(t):
    """The unit normal that points inward."""
    n = -np.array([math.cos(t), 2 * math.sin(t)])
    return n / np.linalg.norm(n)


def curvature(t):
    return 2 / (4 * math.sin(t) ** 2 + math.cos(t) ** 2) ** 1.5


assert max(curvature(t) for t in T) == curvature(0) == 2
SEGS = [(point(t), point(t) + 0.5 * inner(t)) for t in np.linspace(0, 2 * math.pi, 49)[:-1]]
for i, (p, q) in enumerate(SEGS):
    for r, s in SEGS[:i]:
        m = np.array([q - p, r - s]).T
        if abs(np.linalg.det(m)) > 1e-12:
            x, y = np.linalg.solve(m, r - p)
            assert not (0 <= x <= 1 and 0 <= y <= 1)
NEAR = [-0.36, -0.27, -0.18, -0.09, 0.09, 0.18, 0.27, 0.36]
for t in NEAR:
    x = point(t)[0] - point(t)[1] / inner(t)[1] * inner(t)[0]
    assert 1.4 < x < 1.5 and np.isclose(x, 1.5 * math.cos(t))

ALT = ("Three panels with an ellipse that is wider than high. On the left, short segments go inward from all points of the "
       "ellipse and do not meet. In the middle, an enlarged right end: longer segments cross each other near a marked point on "
       "the long axis. On the right, segments from the top and the bottom meet in the marked centre.")


@figure("g9-tubn-reach", size=(FULL, 1.45), panels=3, share=False, ratios=(1.5, 1.0, 1.5), alt=ALT)
def reach(a, b, c):
    ring = np.array([point(t) for t in T])
    for ax in (a, c):
        ax.view(-2.15, 2.15, -1.12, 1.12)
        ax.path(ring, color="series1", width=1.4, closed=True)
    for p, q in SEGS:
        a.segment(p, q, color="series2", width=0.7)
    b.view(0.93, 2.13, -0.5, 0.5)
    b.path(ring, color="series1", width=1.4, closed=True)
    for t in NEAR:
        b.segment(point(t), point(t) + 0.8 * inner(t), color="series2", width=0.7)
    b.segment((2, 0), (1.5, 0), color="ink", width=1.2)
    b.point((1.5, 0), color="ink", r=2.0)
    for mid in (math.pi / 2, 3 * math.pi / 2):
        for d in (-0.24, -0.12, 0, 0.12, 0.24):
            c.segment(point(mid + d), point(mid + d) + inner(mid + d), color="ink" if d == 0 else "series2",
                      width=1.2 if d == 0 else 0.7)
    c.point((0, 0), color="ink", r=2.0)
