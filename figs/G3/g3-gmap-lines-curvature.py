"""G3, Chapter 5, fig:gmap-lines-curvature.

The ellipsoid x^2/A + y^2/B + z^2/C = 1 with A = 1.5^2, B = 1.1^2, C = 0.7^2, and its lines of curvature. They are
the curves where one of the ellipsoidal coordinates is constant: the point of the ellipsoid with the coordinates
C < l1 < B < l2 < A has x^2 = A(A - l1)(A - l2)/((A - B)(A - C)), y^2 = B(B - l1)(l2 - B)/((A - B)(B - C)) and
z^2 = C(l1 - C)(l2 - C)/((A - C)(B - C)). The curves l1 = const (series1) are closed curves around the z axis; the
curves l2 = const (series2) are closed curves around the x axis. Neither family has a direction at the four
umbilics (ink), where l1 = l2 = B: x = +-sqrt(A(A - B)/(A - C)), y = 0, z = +-sqrt(C(B - C)/(A - C)).

The method: the program checks that the points lie on the ellipsoid, that the two families cross at right angles,
and that along each curve the derivative of the unit normal is parallel to the tangent (Rodrigues), so that the
curves are lines of curvature. At the umbilics it checks that the two principal curvatures agree.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

A, B, C = 1.5 ** 2, 1.1 ** 2, 0.7 ** 2
L1 = [C + (B - C) * f for f in (0.12, 0.35, 0.6, 0.85)]
L2 = [B + (A - B) * f for f in (0.15, 0.4, 0.65, 0.9)]
VIEW = (-55, 22)


def ell(u, v):
    return np.array([math.sqrt(A) * math.cos(v) * math.cos(u), math.sqrt(B) * math.cos(v) * math.sin(u),
                     math.sqrt(C) * math.sin(v)])


def c1(l1, t, sign):
    """The curve l1 = const, with l2 = B cos^2 t + A sin^2 t, on the side z >= 0 (sign 1) or z <= 0 (sign -1)."""
    x = math.sqrt(A * (A - l1) / (A - C)) * math.cos(t)
    y = math.sqrt(B * (B - l1) / (B - C)) * math.sin(t)
    z = math.sqrt(C * (l1 - C) * ((B - C) * math.cos(t) ** 2 + (A - C) * math.sin(t) ** 2) / ((A - C) * (B - C)))
    return np.array([x, y, sign * z])


def c2(l2, s, sign):
    """The curve l2 = const, with l1 = C cos^2 s + B sin^2 s, on the side x >= 0 (sign 1) or x <= 0 (sign -1)."""
    l1 = C * math.cos(s) ** 2 + B * math.sin(s) ** 2
    x = math.sqrt(max(A * (A - l1) * (A - l2) / ((A - B) * (A - C)), 0))
    y = math.sqrt(B * (l2 - B) / (A - B)) * math.cos(s)
    z = math.sqrt(C * (l2 - C) / (A - C)) * math.sin(s)
    return np.array([sign * x, y, z])


def normal(p):
    n = np.array([p[0] / A, p[1] / B, p[2] / C])
    return n / np.linalg.norm(n)


def tangent(g, t, h=1e-6):
    return (g(t + h) - g(t - h)) / (2 * h)


for g in [lambda t: c1(L1[1], t, 1), lambda t: c1(L1[2], t, -1), lambda t: c2(L2[0], t, 1), lambda t: c2(L2[3], t, -1)]:
    for t in np.linspace(0.2, 3.0, 8):
        p = g(t)
        assert abs(p @ (p / np.array([A, B, C])) - 1) < 1e-12
        T, dN = tangent(g, t), tangent(lambda s: normal(g(s)), t)
        assert np.linalg.norm(np.cross(T, dN)) < 1e-6 * np.linalg.norm(T) * np.linalg.norm(dN) + 1e-9
for t in (0.4, 1.2):                                      # a crossing point in the octant x, y, z > 0
    p = c1(L1[1], t, 1)
    l2 = B * math.cos(t) ** 2 + A * math.sin(t) ** 2
    s = math.asin(math.sqrt((L1[1] - C) / (B - C)))
    assert np.allclose(p, c2(l2, s, 1), atol=1e-9)
    assert abs(tangent(lambda r: c1(L1[1], r, 1), t) @ tangent(lambda r: c2(l2, r, 1), s)) < 1e-6
UMB = [np.array([sx * math.sqrt(A * (A - B) / (A - C)), 0, sz * math.sqrt(C * (B - C) / (A - C))])
       for sx in (1, -1) for sz in (1, -1)]
for p in UMB:
    assert abs(p @ (p / np.array([A, B, C])) - 1) < 1e-12
    n = normal(p)
    # On the ellipsoid as the level set F = 1, the shape operator at p is Hess F restricted to T_p, over |grad F|.
    H = np.diag([2 / A, 2 / B, 2 / C]) / np.linalg.norm(2 * p / np.array([A, B, C]))
    e1 = np.cross(n, [0, 1.0, 0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(n, e1)
    W = np.array([[e1 @ H @ e1, e1 @ H @ e2], [e2 @ H @ e1, e2 @ H @ e2]])
    k = np.linalg.eigvalsh(W)
    assert abs(k[0] - k[1]) < 1e-12
ALT = ("An ellipsoid covered by two families of closed curves that cross at right angles: one family runs around the "
       "shortest axis, the other around the longest axis. Three marked points, two on the top and one at the lower "
       "edge, and a fourth one hidden on the far side, are where the curves of both families crowd together and turn "
       "around.")


@figure("g3-gmap-lines-curvature", size=(FULL * 0.62, 2.5), panels=1, view=VIEW, alt=ALT)
def lines(a):
    s = Scene(a)
    s.surface(grid(ell, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="muted", edge="muted", width=0.02,
              k=(0.55, 0.95), cull=1)
    ts = np.linspace(0, 2 * math.pi, 145)
    for l1 in L1:
        for sg in (1, -1):
            pts = [c1(l1, t, sg) for t in ts]
            s.curve_front(pts, [normal(p) for p in pts], color="series1", width=0.9, bias=0.08, margin=0.15)
    for l2 in L2:
        for sg in (1, -1):
            pts = [c2(l2, t, sg) for t in ts]
            s.curve_front(pts, [normal(p) for p in pts], color="series2", width=0.9, bias=0.08, margin=0.15)
    for p in UMB:
        if normal(p) @ s.cam.eye > -0.3:        # the umbilic just past the outline still shows
            s.dot(p, r=0.045, color="ink", bias=0.06)
    s.draw()
