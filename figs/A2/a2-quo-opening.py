"""A2, Chapter 2, fig:quo-opening. The plane cut into the cosets of a line.

W is the line spanned by d = (2, 1). Its cosets v + W are the lines parallel to W, drawn for five values of the
height c where they cross the vertical line L, the span of (0, 1). The program checks that each coset meets L in
exactly one point, (0, c), and that v = (2, 1.8) and v' = v - 2d = (-2, -0.2) lie on the same coset: v - v' is in W.
So the cosets match the points of L, and the set of cosets is a copy of a line.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

D = np.array([2.0, 1.0])
CS = [-1.6, -0.8, 0.0, 0.8, 1.6]
COL = ["series2", "series3", "ink", "series4", "series1"]
X0, X1, Y0, Y1 = -3.2, 3.2, -2.3, 2.6
V = np.array([2.0, 1.8])
V2 = V - 2 * D

# each coset {(0, c) + t d} meets L = {(0, s)} where t d_x = 0, so t = 0 and s = c: one point
for c in CS:
    M = np.column_stack([D, [0, -1]])
    t, s = np.linalg.solve(M, [0, -c])
    assert abs(t) < 1e-12 and abs(s - c) < 1e-12
# v and v' lie in one coset: v - v' is a multiple of d, and both are on the line of height c = 0.8
assert np.allclose(V - V2, 2 * D) and abs(V[1] - V[0] / 2 - 0.8) < 1e-12


def clip(c):
    """The part of the line y = x / 2 + c inside the window."""
    xs = np.linspace(X0, X1, 2001)
    ys = xs / 2 + c
    keep = (ys >= Y0) & (ys <= Y1)
    return np.column_stack([xs[keep], ys[keep]])


ALT = ("Five parallel lines of slope one half fill the plane; the middle one, through the origin, is the line W. A "
       "vertical line L through the origin crosses each of them in one point, marked. Two points v and v prime on "
       "the same parallel line are marked; they are two names of one coset.")


@figure("a2-quo-opening", size=(WIDE, 2.55), alt=ALT)
def opening(c):
    c.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    # The line L runs up the y axis, so the 0 goes below right of the origin, under W.
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    for h, col in zip(CS, COL):
        pts = clip(h)
        c.path(pts, color=col, width=style.CURVE if h == 0 else style.VECTOR)
    c.segment((0, Y0), (0, Y1 - 0.1), color="series5", width=1.6)
    c.label((0, Y1 - 0.25), "L", pos="left", color="series5")
    for h, col in zip(CS, COL):
        c.point((0, h), color=col, r=2.2)
    c.label(clip(0)[-1], "W", pos="below", color="ink")
    c.label(clip(0.8)[0], "v + W", pos="above left", color="series4")
    c.point(V, "v", pos="below right", color="series4")
    c.point(V2, "v'", pos="below right", color="series4")
