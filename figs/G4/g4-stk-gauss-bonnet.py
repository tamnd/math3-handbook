"""G4, Chapter 9, fig:stk-gauss-bonnet.

Two panels for the Stokes step of the local Gauss-Bonnet theorem on the geodesic triangle R of the first octant of
the unit sphere, with corners (1, 0, 0), (0, 1, 0), (0, 0, 1). The chart is x(u, v) = (2u, 2v, 1 - u^2 - v^2) /
(1 + u^2 + v^2), positive for the outward normal N, and R is the part u, v >= 0, u^2 + v^2 <= 1 of its domain. The
frame is e1 = x_u / |x_u|, e2 = N x e1, and theta(T) = <de1(T), e2>. The boundary runs once around R,
counterclockwise seen from outside: the equator from (1, 0, 0) to (0, 1, 0), then the meridian up to (0, 0, 1),
then the meridian down to (1, 0, 0). (a) The octant of the sphere with R shaded, arrows on its boundary, and the
frame vector e1 at points of the sides. (b) Against the arc length s in [0, 3 pi / 2]: the change phi of the angle
of the tangent against e1 since the start, counted on the sides only, and the integral of theta from 0 to s.

The program checks the area of R in the chart, pi / 2 = int K dA, that phi' + theta(T) = 0 on the sides, which are
geodesics, and that at the end phi = pi / 2 and the integral of theta = -pi / 2.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere
from mhb.figlib import FULL, figure


def chart(u, v):
    w = 1 + u * u + v * v
    return np.array([2 * u, 2 * v, 1 - u * u - v * v]) / w


def chart_inv(p):
    return p[0] / (1 + p[2]), p[1] / (1 + p[2])


def frame(p):
    u, v = chart_inv(p)
    h = 1e-6
    xu = (chart(u + h, v) - chart(u - h, v)) / (2 * h)
    e1 = xu / np.linalg.norm(xu)
    return e1, np.cross(p, e1)


def side(k, t):
    """The boundary point at the parameter t in [0, pi / 2] of side k; the speed is 1."""
    if k == 0:
        return np.array([math.cos(t), math.sin(t), 0.0])
    if k == 1:
        return np.array([0.0, math.cos(t), math.sin(t)])
    return np.array([math.sin(t), 0.0, math.cos(t)])


H = 1e-5
S, PHI, TH = [0.0], [0.0], [0.0]
for k in range(3):
    ts = np.linspace(0, math.pi / 2, 401)[1:-1]
    prev = None
    for t in ts:
        p = side(k, t)
        T = (side(k, t + H) - side(k, t - H)) / (2 * H)
        e1, e2 = frame(p)
        ang = math.atan2(T @ e2, T @ e1)
        de1 = (frame(side(k, t + H))[0] - frame(side(k, t - H))[0]) / (2 * H)
        th = de1 @ e2
        a1, a2 = frame(side(k, t + H)), frame(side(k, t - H))
        T1 = (side(k, t + 2 * H) - p) / (2 * H)
        dphi = (math.atan2(T1 @ a1[1], T1 @ a1[0]) - math.atan2(T @ a2[1], T @ a2[0])) / (2 * H)
        assert abs(dphi + th) < 1e-3, (k, t, dphi, th)
        s = k * math.pi / 2 + t
        if prev is None:
            S.append(s)
            PHI.append(PHI[-1])
            TH.append(TH[-1])
        else:
            d = (ang - prev[1] + math.pi) % (2 * math.pi) - math.pi
            S.append(s)
            PHI.append(PHI[-1] + d)
            TH.append(TH[-1] + 0.5 * (th + prev[2]) * (s - prev[0]))
        prev = (s, ang, th)
S.append(3 * math.pi / 2)
PHI.append(PHI[-1])
TH.append(TH[-1])
S, PHI, TH = map(np.array, (S, PHI, TH))
assert abs(PHI[-1] - math.pi / 2) < 1e-2 and abs(TH[-1] + math.pi / 2) < 1e-2
us = np.linspace(0, 1, 401)
area = 0.0
for a, b in zip(us[:-1], us[1:]):
    r = 0.5 * (a + b)
    area += 4 / (1 + r * r) ** 2 * r * (b - a) * (math.pi / 2)
assert abs(area - math.pi / 2) < 1e-4
OCT = grid(sphere, 0, math.pi / 2, 0, math.pi / 2, 12, 12)
ALT = ("Two panels. On the left, a triangle on a sphere with three right angles, shaded, with arrows running around "
       "its edges and short arrows of a frame along them. On the right, two curves against arc length: one rises "
       "along a straight line to pi over two at arc length pi over two and then stays level, the other falls to "
       "minus pi over two in the same way, as its mirror image.")
SIZE, RATIOS = (FULL, 2.3), (1, 1.4)


@figure("g4-stk-gauss-bonnet", size=SIZE, panels=2, ratios=RATIOS, view=(40, 25), share=False, alt=ALT)
def gauss_bonnet(a, b):
    s = Scene(a)
    s.surface(OCT, color="series1", edge="muted", width=0.05, k=(0.3, 0.8))
    for k in range(3):
        pts = [side(k, t) for t in np.linspace(0, math.pi / 2, 40)]
        s.curve(pts, color="ink", width=1.0, bias=0.05)
        m = [side(k, t) for t in (0.85, 0.95)]
        s.arrow(m[0], m[1], bias=0.08, color="ink", width=1.0)
        for t in (0.3, 0.75, 1.25):
            p = side(k, t)
            e1 = frame(p)[0]
            s.arrow(p, p + 0.28 * e1, bias=0.1, color="series2", width=0.9)
    for p in np.eye(3):
        s.dot(p, r=0.025)
    s.draw()
    b.axes(0, 3 * math.pi / 2, -math.pi / 2, math.pi / 2, xlabel="s", ylabel="",
           xticks=(math.pi / 2, math.pi, 3 * math.pi / 2), yticks=(-math.pi / 2, math.pi / 2),
           xticklabels=(r"\pi/2", r"\pi", r"3\pi/2"), yticklabels=(r"-\pi/2", r"\pi/2"), over=0.7)
    b.path(list(zip(S, PHI)), color="series1", width=1.0)
    b.path(list(zip(S, TH)), color="series2", width=1.0)
    b.label((S[-1], PHI[-1]), r"\varphi", pos="right", gap=2.0, size="footnotesize", color="series1")
    b.label((S[-1], TH[-1]), r"\textstyle\int \theta", pos="right", gap=2.0, size="footnotesize", color="series2")
