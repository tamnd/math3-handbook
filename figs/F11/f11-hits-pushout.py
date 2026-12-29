"""F11, Chapter 6, fig:hits-pushout. The pushout of B <- A -> C, with the glue paths as a tube from B to C.

The types B and C are two ellipses, B on the left and C on the right, and A is a flat ellipse below them with three
points. The maps f and g are arrows from A to B and to C. For each of the three points a the path glue(a) is an arc
from the point inl(f(a)) of B to the point inr(g(a)) of C, and the region between the lowest and the highest arc is
the tube. The program computes the arcs, checks that each one starts in B and ends in C, that the three arcs do
not meet, that the arrows f and g end on the boundaries of B and C, and that the two long labels lie inside their
ellipses and keep clear of the arcs.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 4.8, 2.7
CB, CC, AX = np.array([0.95, 1.6]), np.array([3.85, 1.6]), (0.75, 0.8)
CA, AA = np.array([2.4, 0.42]), (0.65, 0.22)
XS = [2.05, 2.4, 2.75]                      # the points of A
YS = [1.3, 1.6, 1.9]                        # the heights of f(a) in B and of g(a) in C
X_IN, X_OUT = 1.25, 3.55


def inside(p, c, ax):
    return ((p[0] - c[0]) / ax[0]) ** 2 + ((p[1] - c[1]) / ax[1]) ** 2 < 1


def on_boundary(c, ax, toward):
    """The point of the ellipse (c, ax) on the ray from c toward the point `toward`."""
    d = np.asarray(toward, float) - c
    s = 1 / math.sqrt((d[0] / ax[0]) ** 2 + (d[1] / ax[1]) ** 2)
    return c + s * d


S = np.linspace(0, 1, 101)
ARCS = [np.stack([X_IN + (X_OUT - X_IN) * S, y + 0.12 * np.sin(math.pi * S)], axis=1) for y in YS]
for k, arc in enumerate(ARCS):
    assert inside(arc[0], CB, AX) and inside(arc[-1], CC, AX)
    if k:
        assert np.all(arc[:, 1] - ARCS[k - 1][:, 1] > 0.25)
APTS = [np.array([x, CA[1]]) for x in XS]
assert all(inside(p, CA, AA) for p in APTS)
F_FROM, G_FROM = CA + np.array([-AA[0], 0.0]), CA + np.array([AA[0], 0.0])
F_TO = on_boundary(CB, AX, CB + np.array([0.45, -1.0]))
G_TO = on_boundary(CC, AX, CC + np.array([-0.45, -1.0]))
for p, c in ((F_TO, CB), (G_TO, CC)):
    assert abs(((p[0] - c[0]) / AX[0]) ** 2 + ((p[1] - c[1]) / AX[1]) ** 2 - 1) < 1e-9
# The boxes of the two long labels, at the ends of the highest arc: inl(f(a)) to the left, inr(g(a)) to the right.
LB = (X_IN - 0.68, X_IN - 0.06, YS[2] - 0.08, YS[2] + 0.08)
RB = (X_OUT + 0.06, X_OUT + 0.68, YS[2] - 0.08, YS[2] + 0.08)
for (x0, x1, y0, y1), c in ((LB, CB), (RB, CC)):
    assert all(inside((x, y), c, AX) for x in (x0, x1) for y in (y0, y1))
    for arc in ARCS:
        assert not np.any((arc[:, 0] >= x0) & (arc[:, 0] <= x1) & (arc[:, 1] >= y0) & (arc[:, 1] <= y1))
ALT = ("Two ellipses, B on the left and C on the right, and a flat ellipse A below them with three points. An arrow f "
       "goes from A to B and an arrow g from A to C. Three arcs go from points of B to points of C and form a shaded "
       "tube. The highest arc is named glue of a, from the point inl of f of a in B to the point inr of g of a in C.")


@figure("f11-hits-pushout", size=(W, H), alt=ALT)
def pushout(c):
    c.view(0, W, 0, H)
    for ctr in (CB, CC):
        t = np.linspace(0, 2 * math.pi, 181)
        c.path(np.stack([ctr[0] + AX[0] * np.cos(t), ctr[1] + AX[1] * np.sin(t)], axis=1), color="muted",
               width=0.6, closed=True)
    t = np.linspace(0, 2 * math.pi, 181)
    c.path(np.stack([CA[0] + AA[0] * np.cos(t), CA[1] + AA[1] * np.sin(t)], axis=1), color="muted", width=0.6,
           closed=True)
    c.region(list(ARCS[0]) + list(ARCS[2][::-1]), color="accent", k=0.85)
    for k, arc in enumerate(ARCS):
        c.curve(arc, width=1.0 if k == 2 else 0.6)
        c.point(arc[0], color="ink")
        c.point(arc[-1], color="ink")
    c.label(ARCS[2][50] + np.array([0.0, 0.02]), r"\mathrm{glue}(a)", pos="above", size="footnotesize")
    c.label(ARCS[2][0], r"\mathrm{inl}(f(a))", pos="left", size="footnotesize")
    c.label(ARCS[2][-1], r"\mathrm{inr}(g(a))", pos="right", size="footnotesize")
    for k, p in enumerate(APTS):
        c.point(p, "a" if k == 2 else None, pos="above", color="ink", size="footnotesize")
    c.arrow(F_FROM, F_TO, color="ink", width=0.6, label="f", pos="left", at=0.5)
    c.arrow(G_FROM, G_TO, color="ink", width=0.6, label="g", pos="right", at=0.5)
    c.label((0.3, 0.85), "B", pos="center", size="footnotesize")
    c.label((4.5, 0.85), "C", pos="center", size="footnotesize")
    c.label((CA[0] + AA[0] + 0.2, CA[1] - 0.12), "A", pos="center", size="footnotesize")
