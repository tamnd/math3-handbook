"""G4, Chapter 1, fig:smf-projective.

The affine charts of the real projective plane. Each line through 0 in R^3 is a point of RP^2. A line that is not
in the plane x = 0 meets the plane x = 1 in one point (1, y/x, z/x), and the chart U_0 takes the line to (y/x, z/x);
in the same way for y = 1 and z = 1. The figure draws the line l through 0 and (1, 1.6, 0.6) and a small square of
each plane about the point where l meets it. The dashed line l' through 0 and (0, 1, 0.6) lies in the plane x = 0,
so it never meets x = 1 and is not in the domain of the chart U_0.

The program checks the three meeting points of l and the transition map of the charts U_0 and U_2,
(s, t) -> (1/t, s/t) on t != 0, at random points.
"""

import numpy as np

from mhb.figlib import figure

D = np.array([1.0, 1.6, 0.6])
HITS = [D / D[k] for k in range(3)]
assert np.allclose(HITS[0], (1, 1.6, 0.6)) and np.allclose(HITS[1], (0.625, 1, 0.375))
assert np.allclose(HITS[2], (5 / 3, 8 / 3, 1))
rng = np.random.default_rng(5)
for _ in range(200):
    x = rng.normal(size=3)
    s, t = x[1] / x[0], x[2] / x[0]          # chart U_0
    a, b = x[0] / x[2], x[1] / x[2]          # chart U_2
    assert np.allclose((a, b), (1 / t, s / t))
E = np.array([0.0, 1.0, 0.6])
H = 0.45


def square(k, c):
    """The square of side 2H in the plane x_k = 1 about the point c."""
    i, j = [m for m in range(3) if m != k]
    out = []
    for a, b in ((-H, -H), (H, -H), (H, H), (-H, H)):
        p = np.array(c, float)
        p[i] += a
        p[j] += b
        out.append(p)
    return out


ALT = ("A view in space of the coordinate axes and three small squares: a piece of the plane x equals 1, a piece of "
       "y equals 1 and a piece of z equals 1. A line l through the origin crosses all three squares, and a dot marks "
       "each crossing. A dashed line l prime through the origin lies in the plane x equals 0.")


@figure("g4-smf-projective", size=(4.0, 2.8), view=(25, 18), alt=ALT)
def projective(ax):
    ax.axes3(length=(2.2, 3.4, 1.5), color="muted")
    for k, col in zip(range(3), ("series1", "series2", "series3")):
        ax.polygon3(square(k, HITS[k]), fill=col, k=0.7, opacity=0.6, edge=col)
    ax.segment3((0, 0, 0), 1.15 * HITS[2], color="ink", width=1.1)
    ax.segment3((0, 0, 0), 2.6 * E, color="ink", width=0.7, dash="dashed")
    for k, col in zip(range(3), ("series1", "series2", "series3")):
        ax.point(HITS[k], color=col)
    ax.label(1.15 * HITS[2], r"\ell", pos="right")
    ax.label(2.6 * E, r"\ell'", pos="above")
    ax.label(HITS[0] + np.array([0, 0, H]), "x = 1", pos="above", color="series1", math=False, halo=True)
    ax.label(HITS[1] + np.array([0, 0, -H]), "y = 1", pos="below", color="series2", math=False, gap=14)
    ax.label(HITS[2] + np.array([-H, 0, 0]), "z = 1", pos="above", color="series3", math=False, gap=4)
