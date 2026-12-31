"""G11, Chapter 1, fig:clsp-gauss. Gauss maps of the sphere and of the torus of revolution.

(a) The unit sphere, a point x, the normal x, the tangent plane x + x^perp and the plane x^perp through 0, which is the value of the
Gauss map at x. (b) The torus with the radii R > r has the point F(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v). The
program checks that the normals at (u, v) and at (u + pi, pi - v) are equal, so the two points have the same tangent plane through 0.
It draws the section of the torus by the plane through its axis that contains both points: two circles, an outer point on one and an
inner point on the other, with their normals and tangent lines.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

CAM = Camera(-58, 20)
R, RR = 1.0, 2.0                     # the radius of the sphere; the radii of the torus are RR and r
r = 0.75
X = np.array([0.75, 0.25, 0.62])
X = X / np.linalg.norm(X)
T1 = np.cross([0.0, 0.0, 1.0], X)
T1 /= np.linalg.norm(T1)
T2 = np.cross(X, T1)
assert np.allclose([X @ T1, X @ T2, T1 @ T2], 0)
# The label x^perp sits at the point of the plane x^perp that the camera puts at (-0.25, -0.6) in the picture: left of the
# lower half of the drawn patch, above the outline and below the equator. A search of the picture gave about 3 pt from
# each line there.
XP_AT = np.array([-0.25, -0.6])
_AB = np.linalg.solve(np.column_stack([CAM.project(T1)[:2], CAM.project(T2)[:2]]), XP_AT)
XP = _AB[0] * T1 + _AB[1] * T2
assert np.allclose(CAM.project(XP)[:2], XP_AT) and np.abs(_AB).max() > 0.75   # outside the patch


def F(u, v):
    return np.array([(RR + r * math.cos(v)) * math.cos(u), (RR + r * math.cos(v)) * math.sin(u), r * math.sin(v)])


def normal(u, v, h=1e-6):
    du = (F(u + h, v) - F(u - h, v)) / (2 * h)
    dv = (F(u, v + h) - F(u, v - h)) / (2 * h)
    n = np.cross(du, dv)
    return n / np.linalg.norm(n)


for u in np.linspace(0, 6, 7):
    for v in np.linspace(-1.4, 1.4, 7):
        assert np.allclose(normal(u, v), normal(u + math.pi, math.pi - v), atol=1e-6)
V = 0.6
OUT = F(0, V)[[0, 2]]
INN = F(math.pi, math.pi - V)[[0, 2]]
NV = normal(0, V)[[0, 2]]
assert np.allclose(NV, normal(math.pi, math.pi - V)[[0, 2]], atol=1e-6) and np.allclose(NV, [math.cos(V), math.sin(V)])
assert np.allclose(INN, [-RR + r * math.cos(V), r * math.sin(V)])   # on the left circle, on the side of the axis

ALT = ("Two panels. On the left, a sphere with a point x, an arrow for the normal x at that point, a square patch of the tangent plane "
       "at x, and a parallel square patch through the centre 0. On the right, two circles side by side with a dashed vertical axis "
       "between them, the section of a torus. A point on the outer side of the right circle and a point on the inner side of the left "
       "circle have parallel arrows n and parallel tangent lines.")


@figure("g11-clsp-gauss", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), view=(-58, 20), alt=ALT)
def gauss(a, b):
    a.camera = CAM
    a.circle((0, 0), R, color="ink", width=0.9)                      # the outline of the sphere
    th = np.linspace(0, 2 * math.pi, 121)
    eq = np.stack([np.cos(th), np.sin(th), 0 * th], axis=1)
    front = CAM.depth(eq) >= 0
    for i in range(120):
        a.segment(eq[i], eq[i + 1], color="muted", width=0.5, dash="solid" if front[i] else "dashed")
    for c, h, col in ((X, 0.55, "series1"), (np.zeros(3), 0.75, "series2")):
        a.polygon3([c + h * (sx * T1 + sy * T2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=col, k=0.8,
                   opacity=0.7, edge=col)
    a.arrow3(X, X + 0.65 * X, color="ink", width=1.0, label="x", pos="right")
    a.point(X, color="series1")
    a.point(np.zeros(3), "0", pos="left", color="series2", gap=3)
    a.label(X - 0.55 * (T1 + T2), r"x + x^\perp", pos="right", color="series1", gap=3)
    a.label(XP, r"x^\perp", pos="center", color="series2")
    for cx in (-RR, RR):
        b.circle((cx, 0), r, color="ink", width=1.0)
    b.segment((0, -1.15), (0, 1.15), color="muted", width=0.6, dash="dashed")
    tang = np.array([-NV[1], NV[0]])
    for p, col in ((OUT, "series1"), (INN, "series2")):
        b.segment(p - 0.75 * tang, p + 0.75 * tang, color=col, width=0.9)
        b.arrow(p, p + 0.7 * NV, color=col, width=1.0, label="n", pos="above right")
        b.point(p, color=col)
    b.label((0, 1.15), r"\text{axis}", pos="above", color="muted", gap=2, size="footnotesize")
