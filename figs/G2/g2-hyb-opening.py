"""G2, Chapter 10, fig:hyb-opening. A triangle on the hyperboloid.

The upper sheet of x1^2 + x2^2 - x3^2 = -1 is drawn by its circles of constant height and its meridians. The
light cone x1^2 + x2^2 = x3^2 is drawn by its rim and two of its lines. The three sides of the triangle PQR are cut
from the sheet by planes through 0. The program checks that each point lies on the sheet and that each side lies
in the plane through 0 and its two ends.
"""

import numpy as np

from mhb.figlib import figure


def form(x, y):
    return x[0] * y[0] + x[1] * y[1] - x[2] * y[2]


def point(r, phi):
    return np.array([np.sinh(r) * np.cos(phi), np.sinh(r) * np.sin(phi), np.cosh(r)])


def geodesic(x, y, n=60):
    d = np.arccosh(-form(x, y))
    return [(np.sinh((1 - t) * d) * x + np.sinh(t * d) * y) / np.sinh(d) for t in np.linspace(0, 1, n)]


RMAX = 1.5
P, Q, R = point(1.2, 0.384 - 0.9), point(1.2, 0.384 + 0.9), point(0.7, 0.384 + np.pi)
for v in (P, Q, R):
    assert abs(form(v, v) + 1) < 1e-12
for a, b in ((P, Q), (Q, R), (R, P)):
    n = np.cross(a, b)
    assert all(abs(np.dot(n, g)) < 1e-9 and abs(form(g, g) + 1) < 1e-9 for g in geodesic(a, b))

ALT = ("A bowl-shaped surface opens upward above the origin: the upper sheet of a hyperboloid, drawn with "
       "horizontal circles and lines that climb it. A wider cone with its tip at the origin surrounds it, and the "
       "bowl comes closer to the cone as it rises. On the bowl lies a triangle PQR in colour. Its sides are "
       "curves that bend toward the bottom of the bowl.")


@figure("g2-hyb-opening", size=(3.6, 2.9), view=(22, 38), alt=ALT)
def opening(c):
    top = np.cosh(RMAX)
    phis = np.linspace(0, 2 * np.pi, 145)
    c.curve([(top * np.cos(t), top * np.sin(t), top) for t in phis], color="muted", width=0.5, dash="dashed")
    for t in (np.radians(22 + 90), np.radians(22 - 90)):
        c.segment3((0, 0, 0), (top * np.cos(t), top * np.sin(t), top), color="muted", width=0.5, dash="dashed")
    for r in np.linspace(0.3, RMAX, 5):
        c.curve([point(r, t) for t in phis], color="muted", width=0.4)
    for k in range(16):
        t = 2 * np.pi * k / 16
        c.curve([point(r, t) for r in np.linspace(0, RMAX, 40)], color="muted", width=0.4)
    for a, b in ((P, Q), (Q, R), (R, P)):
        c.curve(geodesic(a, b), color="accent", width=1.2)
    n0 = len(c.items)
    c.point(P, "P", pos="below")
    c.point(Q, "Q", pos="right")
    c.point(R, "R", pos="left")
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True  # the labels sit on the mesh of the hyperboloid
    c.point((0, 0, 0), "0", pos="below")
