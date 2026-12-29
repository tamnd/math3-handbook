"""C17, Chapter 8, fig:cprg-robust. A robust linear constraint with an ellipsoid of normals.

(a) U = {abar + P u : |u| <= 1} with abar = (1, 1) and P = diag(0.4, 0.2), an ellipse in the (a1, a2) plane.
(b) The lines a^T x = 1 for eight points a on the boundary of U, the nominal line abar^T x = 1 dashed, and the robust
set abar^T x + |P^T x| <= 1 (shaded, clipped to a box). In the direction d (a unit vector) the robust set reaches
r(d) = 1 / (abar^T d + |P^T d|) when the denominator is positive, and is unbounded otherwise.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ABAR = np.array([1.0, 1.0])
P = np.diag([0.4, 0.2])
LO, HI = -1.2, 1.8


def box_exit(d):
    ts = []
    for k in range(2):
        if d[k] > 0:
            ts.append(HI / d[k])
        elif d[k] < 0:
            ts.append(LO / d[k])
    return min(ts)


def reach(d):
    den = float(ABAR @ d + np.linalg.norm(P.T @ d))
    return 1 / den if den > 0 else math.inf


ANGLES = np.linspace(0, 2 * math.pi, 2881)[:-1]
REGION = []
CURVE = []
for t in ANGLES:
    d = np.array([math.cos(t), math.sin(t)])
    r = min(box_exit(d), reach(d))
    REGION.append(tuple(r * d))
    if reach(d) < box_exit(d):
        CURVE.append(tuple(reach(d) * d))
# The curve is one arc: cut the cyclic list where the gap is.
gaps = [i for i in range(1, len(CURVE)) if math.dist(CURVE[i - 1], CURVE[i]) > 0.1]
if gaps:
    CURVE = CURVE[gaps[0]:] + CURVE[:gaps[0]]
for x in CURVE:
    x = np.array(x)
    assert abs(ABAR @ x + np.linalg.norm(P.T @ x) - 1) < 1e-9
assert abs(reach(np.array([1.0, 0.0])) - 1 / 1.4) < 1e-12

PHIS = [k * math.pi / 4 for k in range(8)]
NORMALS = [ABAR + P @ np.array([math.cos(p), math.sin(p)]) for p in PHIS]


def clip_line(a):
    """The segment of a^T x = 1 inside the box [LO, HI]^2."""
    pts = []
    for c in (LO, HI):
        y = (1 - a[0] * c) / a[1]
        if LO - 1e-12 <= y <= HI + 1e-12:
            pts.append((c, y))
        x = (1 - a[1] * c) / a[0]
        if LO - 1e-12 <= x <= HI + 1e-12:
            pts.append((x, c))
    pts.sort()
    return pts[0], pts[-1]


ELL = [tuple(ABAR + P @ np.array([math.cos(t), math.sin(t)])) for t in np.linspace(0, 2 * math.pi, 181)[:-1]]

ALT = ("Two panels. Left: in the (a1, a2) plane, a flat ellipse centred at (1, 1), wider than tall, with eight "
       "marked points on its boundary. Right: in the (x1, x2) plane, eight thin lines with slopes near minus 1, "
       "the dashed line x1 + x2 = 1, and a shaded region below and to the left of all the lines whose upper "
       "right boundary is a smooth curve that touches every line.")


@figure("c17-cprg-robust", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def robust(a, b):
    a.view(-0.15, 1.75, -0.15, 1.55)
    a.segment((-0.1, 0), (1.7, 0), color="muted", width=0.5, arrow="->")
    a.segment((0, -0.1), (0, 1.5), color="muted", width=0.5, arrow="->")
    a.region(ELL, color="accent", k=0.8, edge="accent", width=1.2)
    for n in NORMALS:
        a.point(tuple(n), "", pos="left")
    a.point(tuple(ABAR), r"\bar a", pos="below")
    a.label((1.7, 0), "a_1", pos="below", gap=3)
    a.label((0, 1.5), "a_2", pos="left", gap=3)
    a.caption = r"the set $U$ of normals"

    b.view(LO - 0.15, HI + 0.15, LO - 0.15, HI + 0.15)
    b.region(REGION, color="accent", k=0.88, edge=None, width=0)
    for n in NORMALS:
        p, q = clip_line(n)
        b.segment(p, q, color="muted", width=0.5)
    p, q = clip_line(ABAR)
    b.segment(p, q, color="ink", width=0.8, dash="dashed")
    b.path(CURVE, color="accent", width=1.3)
    b.segment((LO, 0), (HI, 0), color="muted", width=0.5, arrow="->")
    b.segment((0, LO), (0, HI), color="muted", width=0.5, arrow="->")
    b.label((HI, 0), "x_1", pos="above", gap=3)
    b.label((0, HI), "x_2", pos="right", gap=3)
    b.caption = r"$\bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le 1$"
