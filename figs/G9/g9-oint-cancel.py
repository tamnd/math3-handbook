"""G9, Chapter 4, fig:oint-cancel. The oriented preimage of Z under a homotopy.

The rectangle is [0, 1] x X for an arc X, with the coordinates (t, x). At t = 0 there are three points with the signs +, -, +,
and at t = 1 there is one point with the sign +. One arc joins the points + and - of the side t = 0, and one arc goes
across. W is directed such that (normal, W) is positive, where the normal points in the direction of growing x at a
point +. The program checks these directions with determinants, and that the arcs do not meet.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LONG = 2.3
A = np.linspace(-math.pi / 2, math.pi / 2, 81)
BACK = np.stack([0.62 * np.cos(A), 0.37 + 0.17 * np.sin(A)], axis=1)            # from x = 0.20 to x = 0.54
S = np.linspace(0, 1, 121)
ACROSS = np.stack([S, 0.84 - 0.38 * S * S * (3 - 2 * S)], axis=1)[::-1]          # from t = 1 to t = 0
assert np.linalg.norm(BACK[:, None] - ACROSS[None], axis=2).min() > 0.08

# the points: (t, x, sign); at a point + the normal of W is (0, 1), at a point - it is (0, -1)
LOW, MID, HIGH, ONE = (0, 0.20, 1), (0, 0.54, -1), (0, 0.84, 1), (1, 0.46, 1)


def direction(sign):
    """The tangent w of W at an end with det(normal, w) > 0 in the coordinates (t, x)."""
    for w in ((1, 0), (-1, 0)):
        if np.linalg.det([(0, sign), w]) > 0:
            return np.array(w, float)


assert np.allclose(direction(1), (-1, 0)) and np.allclose(direction(-1), (1, 0))
BACK = BACK[::-1]               # W leaves the side t = 0 at the point - and comes back at the point +
for curve, first, last in ((BACK, MID, LOW), (ACROSS, ONE, HIGH)):
    for p, i in ((first, 0), (last, -2)):
        d = curve[i + 1] - curve[i]
        assert np.allclose(curve[0 if i == 0 else -1], p[:2]) and d @ direction(p[2]) > 0
assert LOW[2] + MID[2] + HIGH[2] == ONE[2]

ALT = ("A rectangle with three marked points on its left side, with the signs plus, minus and plus from bottom to top, and one "
       "point with the sign plus on its right side. A directed arc joins the lower two points of the left side. A second arc "
       "goes from the point on the right side to the upper point on the left side.")


@figure("g9-oint-cancel", size=(FULL * 0.85, 2.05), alt=ALT)
def cancel(ax):
    ax.view(-0.4, LONG + 0.4, -0.2, 1.05)
    for y in (0, 1):
        ax.segment((0, y), (LONG, y), color="muted", width=0.6)
    for t in (0, LONG):
        ax.segment((t, 0), (t, 1), color="series2", width=1.4)
    for curve in (BACK, ACROSS):
        pts = [(LONG * t, x) for t, x in curve]
        m = len(pts) * (3 if curve is BACK else 5) // 10
        ax.path(pts, color="series1", width=1.4)
        ax.path(pts[m - 12:m + 1], color="series1", width=1.4, arrow="->")
    for t, x, s in (LOW, MID, HIGH, ONE):
        ax.point((LONG * t, x), color="ink", r=2.0)
        ax.label((LONG * t, x), "+1" if s > 0 else "-1", pos="left" if t == 0 else "right", gap=5)
    ax.label((0, 0), "t = 0", pos="below", gap=5)
    ax.label((LONG, 0), "t = 1", pos="below", gap=5)
    ax.label((LONG * 0.62, 0.37), "W", pos="right", color="series1", gap=5)
