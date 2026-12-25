"""G9, Chapter 11, fig:hpri-loop. A path in a plane set with two holes, and a loop along it with a given mean.

The loop runs from b to the end of the path and back. In (b) the time that the loop spends near a point is the density
exp(l . x), up to a factor, for the length of the path. Newton's method finds the vector l for which the mean is g. The program
checks the mean, that g is inside the triangle, and that the path stays in the set.
"""

import numpy as np

from mhb.figlib import FULL, figure

G = np.array([-0.05, 0.05])
KNOTS = np.array([(-1.55, -0.62), (-1.0, -0.42), (-0.82, 0.3), (-0.1, 0.8), (0.55, 0.45), (0.62, -0.25), (0.35, -0.75)])
CORNERS = [1, 3, 6]
HOLES = [(np.array([-0.08, 0.02]), 0.48), (np.array([1.2, 0.2]), 0.3)]


def spline(p, n=40):
    """A curve through the points p (Catmull and Rom)."""
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.arange(n)[:, None] / n
    out = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
           for a, b, c, d in zip(q, q[1:], q[2:], q[3:])]
    return np.vstack([*out, p[-1:]])


PATH = spline(KNOTS)
MID, LENGTH = (PATH[1:] + PATH[:-1]) / 2, np.linalg.norm(np.diff(PATH, axis=0), axis=1)
L = np.zeros(2)
for _ in range(50):
    W = LENGTH * np.exp(MID @ L)
    W /= W.sum()
    M = W @ MID
    X = MID - M
    L = L - np.linalg.solve((X * W[:, None]).T @ X, M - G)
assert np.allclose(W @ MID, G)
DENSITY = W / LENGTH
RIM = np.array([((2.02 + 0.1 * np.cos(3 * t)) * np.cos(t), (1.2 + 0.08 * np.sin(2 * t)) * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 121)[:-1]])
for c, r in HOLES:
    assert np.linalg.norm(PATH - c, axis=1).min() > r + 0.05
assert np.all((PATH[:, 0] / 1.9) ** 2 + (PATH[:, 1] / 1.1) ** 2 < 1)
CO = np.linalg.solve(np.vstack([KNOTS[CORNERS].T, np.ones(3)]), [*G, 1])
assert CO.min() > 0.1

ALT = ("Two panels with the same region that has two round holes. A curve starts at a point b at the left, goes up "
       "over the larger hole and ends at its lower right. A point g is in this hole. On the left, a dashed triangle "
       "with corners on the curve has g inside. On the right, the curve is thin near b and gets thicker toward its "
       "other end.")


@figure("g9-hpri-loop", size=(FULL, 1.75), panels=2, alt=ALT)
def loop(a, b):
    for ax in (a, b):
        ax.view(-2.2, 2.2, -1.32, 1.32)
        ax.region(RIM, color="series1", k=0.86, edge="series1", width=0.6)
        for c, r in HOLES:
            ax.circle(c, r, color="series1", width=0.6, fill="white")
        ax.label((1.62, -0.5), r"\Omega", pos="center")
    a.path(KNOTS[CORNERS], color="ink", width=0.6, dash="dashed", closed=True)
    a.path(PATH, color="series2", width=1.3)
    for i in CORNERS:
        a.point(KNOTS[i], color="ink", r=1.7)
    d = np.gradient(PATH, axis=0)
    side = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None]
    half = np.append(DENSITY, DENSITY[-1]) / DENSITY.max()
    half = (0.008 + 0.075 * half)[:, None] * side
    b.path(np.concatenate([PATH + half, (PATH - half)[::-1]]), color=None, closed=True, fill="series2")
    for ax in (a, b):
        ax.point(KNOTS[0], "b", pos="above", color="ink", r=1.9)
        ax.point(G, "g", pos="left", color="series5", r=1.9)
