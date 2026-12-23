"""G8, Chapter 9, fig:rtop-sphere.

(a) The ellipsoid with the half axes 0.7, 0.75, 0.9 and flow lines of the field X, the tangential part of the vector (0, 0, -1), from the pole p to
the pole q. (b) The angle between X and the shortest geodesic to p along three of these lines, as a function of their arc length.

The program checks that K >= 1.0754, that d(p, q) = 2.5231, and that the height z decreases along each geodesic from p up to the cut point,
in 88 directions. (By symmetry the cut point is the first point on one of the planes x = 0 and y = 0.) So X makes an angle of more than 90
degrees with the initial vector of each shortest geodesic to p. The distances come from the inverse of the exponential map, by Newton's method.
"""

import math

import numpy as np

from g8lcckit import Scene, ellipsoid, grid
from g8rcurkit import Plot
from g8svarkit import draw_curve, flow, simpson
from mhb.figlib import FULL, figure

AXES = np.array([0.7, 0.75, 0.9])
P = np.array([0, 0, 0.9])
KMIN = 0.49 / (0.75 * 0.9) ** 2
assert abs(KMIN - 1.0754) < 5e-5
HALF = simpson(lambda u: math.hypot(0.7 * math.cos(u), 0.9 * math.sin(u)), 0, math.pi)
OTHER = simpson(lambda u: math.hypot(0.75 * math.cos(u), 0.9 * math.sin(u)), 0, math.pi)
DIST = min(HALF, OTHER)
assert abs(DIST - 2.5231) < 5e-5 and DIST > math.pi / 2
F = np.radians(np.arange(1, 90))
Y = flow(AXES, P, [(math.cos(t), math.sin(t), 0) for t in F], 600, 0.005)
for j in range(len(F)):
    k = next(k for k in range(1, 601) if min(Y[k, j, 0], Y[k, j, 1]) <= 0)
    assert (np.diff(Y[:k, j, 2]) < 0).all()


def field(x):
    """The unit vector in the direction of X at x."""
    m = x / AXES ** 2
    m = m / np.linalg.norm(m)
    v = np.array([0, 0, -1.0]) + m[2] * m
    return v / np.linalg.norm(v)


def line(t):
    """The flow line of X that leaves p in the direction t, with its arc length, up to the distance of about 0.02 from q."""
    x = np.array([0.7 * 0.02 * math.cos(t), 0.75 * 0.02 * math.sin(t), 0.9 * math.sqrt(1 - 0.0004)])
    out, h = [x], 0.005
    while x[2] > -0.9 * math.cos(0.02):
        k1 = field(x)
        k2 = field(x + h / 2 * k1)
        k3 = field(x + h / 2 * k2)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + field(x + h * k3))
        x = x / np.linalg.norm(x / AXES)
        out.append(x)
    return np.array(out)


def exp(V):
    return flow(AXES, P, [(v[0], v[1], 0) for v in V], 40, 1 / 40)[-1, :, :3]


def angles(pts):
    """d(p, x) and the angle between X and the shortest geodesic from x to p, for the points x of a flow line, one after the other."""
    v, out = pts[0][:2], []
    for x in pts:
        for _ in range(40):
            E = exp([v, v + (1e-5, 0), v + (0, 1e-5)])
            J = np.array([(E[1] - E[0]) / 1e-5, (E[2] - E[0]) / 1e-5]).T
            step = np.linalg.lstsq(J, x - E[0], rcond=None)[0]
            v = v + step * min(1, 0.3 / (np.linalg.norm(step) + 1e-12))
            if np.linalg.norm(step) < 1e-8:
                break
        assert min(v) >= -1e-6 and np.linalg.norm(exp([v])[0] - x) < 1e-5
        w = flow(AXES, P, [(v[0], v[1], 0)], 40, 1 / 40)[-1, 0, 3:6]
        out.append((float(np.linalg.norm(v)), math.acos(max(-1.0, min(1.0, float(-field(x) @ w) / np.linalg.norm(w))))))
    return out


SHOW = {15: "series1", 30: "series2", 60: "series3"}
GRAPHS = {}
for t in SHOW:
    L = line(math.radians(t))
    I = [*range(0, 400, 20), *range(400, len(L), 5)]
    A = angles([L[i] for i in I])
    assert all(d < DIST for d, _ in A) and all(a > 2.29 for _, a in A) and all(a > 3 for _, a in A[:20])
    assert all(A[i][0] < A[i + 1][0] for i in range(len(A) - 1))
    GRAPHS[t] = [(0.014 + 0.005 * i, a) for i, (_, a) in zip(I, A)]
ALT = ("On the left an ellipsoid with a point p at its top and q at its bottom, and curves between them like meridians. On the right three "
       "curves that start a little below the level pi and bend down at the right end, far above a dashed line at the level pi/2.")


@figure("g8-rtop-sphere", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.3), share=False, view=(25, 14), alt=ALT)
def picture(a, b):
    b.camera = None
    c = Scene(a)
    c.surface(grid(lambda s, t: ellipsoid(s, t, AXES), 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.35, 0.95))
    c.draw()
    eye = np.array(c.cam.eye)
    for k in range(12):
        t = k * math.pi / 6
        L = np.array([P, *line(t)[::10], -P])
        draw_curve(a, L, eye, w=1 / AXES ** 2, color="series4", width=1.3)
        if (L[len(L) // 2] / AXES ** 2) @ eye > 0.3:
            m = len(L) // 2
            a.arrow(L[m], L[m + 2], color="series4", width=1.3)
    a.point(P, "p", pos="above", r=1.7)
    a.point(-P, "q", pos="below", r=1.7)
    p = Plot(b, (0, 2.8), (0, 3.5), xlabel="s", W=2.6, H=2.1, xticks=[(1, "1"), (2, "2")],
             yticks=[(math.pi / 2, r"\frac{\pi}{2}"), (math.pi, r"\pi")])
    for y in (math.pi / 2, math.pi):
        p.path([(0, y), (2.75, y)], color="muted", width=0.4, dash="dashed")
    for t, color in SHOW.items():
        p.path(GRAPHS[t], color=color, width=1.2)
