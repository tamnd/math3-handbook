"""G3, Chapter 8, fig:geo-curvature-split.

The circle of latitude v0 = 0.7 on the unit sphere, with its curvature vector kappa n at one point p, split into the
normal part k_n N (toward the centre of the sphere) and the tangent part kappa_g N x T (toward the north). Left: in space.
Right: in the plane of the meridian through p, where the three vectors form a right triangle.

The method: the program finds the curvature vector of the unit-speed circle by central differences and checks that
k_n = <kappa n, N> = -1, kappa_g = <kappa n, N x T> = tan v0, and kappa^2 = k_n^2 + kappa_g^2 = 1 / cos^2 v0, to 1e-6.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import sphere
from mhb.figlib import FULL, figure

V0 = 0.7
C = math.cos(V0)


def alpha(s):
    return sphere(s / C, V0)


h = 1e-4
KN = (alpha(h) - 2 * alpha(0) + alpha(-h)) / h ** 2
T = (alpha(h) - alpha(-h)) / (2 * h)
P = alpha(0)
N = P
U = np.cross(N, T)
kn, kg = float(KN @ N), float(KN @ U)
assert abs(kn + 1) < 1e-6 and abs(kg - math.tan(V0)) < 1e-6
assert abs(KN @ KN - kn ** 2 - kg ** 2) < 1e-6 and abs(KN @ KN - 1 / C ** 2) < 1e-6
SC = 0.6
ALT = ("Two panels. Left: a ball with a circle of latitude in its northern half, and at one point of the circle "
       "three arrows: one level arrow pointing toward the vertical axis, one pointing toward the centre of the "
       "ball, and one tangent to the ball pointing north. Right: a cut through the ball along a meridian, where the "
       "three arrows form a right triangle.")


VIEW = {"view": (-35, 15), "alt": ALT}


@figure("g3-geo-curvature-split", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.0), share=False, **VIEW)
def curvature_split(a, b):
    s = Scene(a)
    s.surface(grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18), color="light", edge="muted",
              width=0.03, k=(0.15, 0.7), opacity=0.55)
    s.curve([sphere(t, V0) for t in np.linspace(0, 2 * math.pi, 121)], color="ink", width=0.9, bias=0.05)
    s.arrow(P, P + SC * KN, color="series1", width=1.0, bias=0.6)
    s.arrow(P, P + SC * kn * N, color="series2", width=1.0, bias=0.6)
    s.arrow(P, P + SC * kg * U, color="series3", width=1.0, bias=0.6)
    s.curve([P + SC * kn * N, P + SC * KN, P + SC * kg * U], color="muted", width=0.4, bias=0.6,
            dash="dashed")
    s.dot(P, r=0.03, bias=0.7)
    s.draw()
    a.label(P, r"\mathbf{p}", pos="right")
    b.camera = None
    th = np.linspace(0, 2 * math.pi, 181)
    b.path(np.c_[np.cos(th), np.sin(th)], color="muted", width=0.5)
    b.segment((0, -1.15), (0, 1.25), color="muted", dash="dashed", width=0.4)
    p = np.array([C, math.sin(V0)])
    knv = SC * np.array([KN[0], KN[2]])
    nv = SC * kn * p
    uv = SC * kg * np.array([U[0], U[2]])
    b.segment((0, p[1]), p, color="muted", width=0.4)
    b.segment((0, 0), p, color="muted", width=0.4)
    b.arrow(p, p + knv, color="series1", width=1.0, label=r"\kappa\mathbf{n}", pos="above")
    b.arrow(p, p + nv, color="series2", width=1.0, label=r"k_n\mathbf{N}", pos="below right", at=0.55)
    b.arrow(p, p + uv, color="series3", width=1.0, label=r"\kappa_g\,\mathbf{N}\times\mathbf{T}", pos="above right")
    b.segment(p + nv, p + knv, color="muted", width=0.4, dash="dashed")
    b.segment(p + uv, p + knv, color="muted", width=0.4, dash="dashed")
    b.right_angle(p, p + nv, p + uv)
    b.point(p, r"\mathbf{p}", pos="right")
    b.angle((0, 0), (1, 0), p, label="v_0", r=22)
