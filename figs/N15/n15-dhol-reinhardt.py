"""N15, Chapter 3, fig:dhol-reinhardt. Logarithmic images of four complete Reinhardt domains.

The program checks with random pairs of points that the first three sets are convex and the last one is not.
"""

import numpy as np

from mhb.figlib import FULL, figure

L = -2.3
TOP = 1.2
L2 = np.log(2)
TESTS = [lambda s, t: np.exp(2 * s) + np.exp(2 * t) < 1,
         lambda s, t: np.exp(2 * s) + np.exp(4 * t) < 1,
         lambda s, t: (s < L2) & (t < L2) & (s + t < L2),
         lambda s, t: (s < 0) | (t < 0)]
rng = np.random.default_rng(7)
P, Q = L + (TOP - L) * rng.random((2, 9000, 2))
for i, f in enumerate(TESTS):
    ok = f(*P.T) & f(*Q.T)
    assert ok.sum() > 1000 and np.all(f(*((P + Q)[ok] / 2).T)) == (i < 3)


def edge(p):
    """The curve |z|^2 + |w|^p = 1 in logarithms, from the left side to the bottom."""
    u = np.linspace(L, 0, 700)[:-1]
    v = np.log(1 - np.exp(2 * u)) / p
    keep = v > L
    u, v = np.append(u[keep], np.log(1 - np.exp(p * L)) / 2), np.append(v[keep], L)
    pts = np.column_stack([u, v])
    far = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    take = np.searchsorted(far, np.linspace(0, far[-1], 90))
    return [tuple(q) for q in pts[np.minimum(take, len(pts) - 1)]]


LINES = [edge(2), edge(4), [(L, L2), (0, L2), (L2, 0), (L2, L)], [(TOP - 0.2, 0), (0, 0), (0, TOP - 0.2)]]
FILL = [[(L, L), *LINES[0]], [(L, L), *LINES[1]], [(L, L), *LINES[2]],
        [(L, L), (TOP, L), (TOP, 0), (0, 0), (0, TOP), (L, TOP)]]

ALT = ("Four charts with the axes s and t. Each shows a filled set without an end on the left and below. 1: the set "
       "under a curve with a round corner near the origin. 2: a similar set with a corner of another shape. 3: a "
       "quarter plane with its corner cut off by a sloping line. 4: all points with s below 0 or t below 0, a set "
       "with an inner corner at the origin.")


@figure("n15-dhol-reinhardt", size=(FULL, 1.55), panels=4, alt=ALT)
def reinhardt(a, b, c, d):
    for p, line, fill in zip((a, b, c, d), LINES, FILL):
        p.view(L - 0.1, TOP + 0.45, L - 0.1, TOP + 0.45)
        p.region(fill, k=0.82)
        p.path(line, color="accent", width=1.3)
        p.axes(L, TOP, L, TOP, xlabel="s", ylabel="t", xticks=(), yticks=(), zero="", over=0.08)
    a.caption, b.caption, c.caption, d.caption = "ball", "ellipsoid", "part of a bidisc", "not convex"
