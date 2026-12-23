"""G8, Chapter 9, fig:rtop-klingenberg.

(a) The spheroid with the half axes 1, 1, 0.6, its equator c and the parallels c_s at the arc length s = 0.2, 0.4, 0.6 from it, with the
points x_s, y_s at opposite meridians and the geodesic over the pole between them. (b) The distance from x_s to c_s(t) as a function of the angle t.

For s > 0 the program follows the geodesics from x_s that start towards the pole with the angle beta to the parallel until they come back to the
parallel. It checks that t increases with beta from 0 to pi, that the length increases with t, and that the length at t = pi is 2.5527 - 2s. For
s = 0 the equator itself is used up to its first conjugate point, at t = 0.6 pi. It compares with geodesics that start away from the pole.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from g8rcurkit import Plot
from g8svarkit import draw_curve, flow, simpson
from mhb.figlib import FULL, figure

C = 0.6
AXES = (1.0, 1.0, C)
speed = lambda u: math.sqrt(math.sin(u) ** 2 + (C * math.cos(u)) ** 2)
HALF = simpson(speed, 0, math.pi)
assert abs(HALF - 2.5527) < 5e-5


def latitude(s):
    """The angle u of the point (cos u, C sin u) of the meridian at the arc length s from the equator."""
    u = 0.0
    for _ in range(500):
        k = 1 / speed(u + s / 1000 / speed(u))
        u += s / 500 * k
    return u


def returns(s, betas, h=0.005, times=1000):
    """The pairs (t, length) at which the geodesics from x_s with the angles betas come back to the parallel."""
    u = latitude(s)
    p = np.array([math.cos(u), 0.0, C * math.sin(u)])
    north = np.array([-math.sin(u), 0.0, C * math.cos(u)]) / speed(u)
    Y = flow(AXES, p, [math.cos(b) * np.array([0, 1.0, 0]) + math.sin(b) * north for b in betas], times, h)
    out = []
    for j, b in enumerate(betas):
        g = (Y[:, j, 2] - p[2]) * (1 if b > 0 else -1)
        i = next(i for i in range(2, len(g)) if g[i] <= 0)
        w = g[i - 1] / (g[i - 1] - g[i])
        q = (1 - w) * Y[i - 1, j, :3] + w * Y[i, j, :3]
        out.append((math.atan2(q[1], q[0]) % (2 * math.pi), (i - 1 + w) * h))
    return out


BETAS = [math.pi / 2 * (k / 60) ** 1.3 for k in range(1, 60)]
CURVES = {}
for s in (0.0, 0.2, 0.4, 0.6):
    pts = [q for q in returns(s, BETAS)] + [(math.pi, HALF - 2 * s)]
    pts = [(0.0, 0.0)] + ([(C * math.pi, C * math.pi)] if s == 0 else []) + [q for q in pts if s > 0 or q[0] > C * math.pi + 2e-3]
    for q, r in zip(pts[:-1], pts[1:]):
        assert r[0] > q[0] and r[1] > q[1]
    if s > 0:  # the geodesics away from the pole are longer
        for t, length in returns(s, [-b for b in BETAS], times=1400):
            if t <= math.pi:
                assert length > np.interp(t, *np.array(pts).T) - 1e-6
    CURVES[s] = pts
grids = np.linspace(0.3, math.pi, 40)
values = [np.interp(grids, *np.array(CURVES[s]).T) for s in (0.0, 0.2, 0.4, 0.6)]
assert all((v > w).all() for v, w in zip(values[:-1], values[1:]))
COLORS = {0.0: "ink", 0.2: "series1", 0.4: "series2", 0.6: "series3"}
ALT = ("On the left a flat spheroid with its equator and three smaller circles above it. From a point on each circle a curve goes over the pole to "
       "the opposite point. On the right four curves with a flat top at t = pi, one below the other.")


@figure("g8-rtop-klingenberg", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), share=False, view=(0, 34), alt=ALT)
def picture(a, b):
    b.camera = None
    c = Scene(a)
    c.surface(grid(lambda u, t: np.array([math.sin(u) * math.cos(t), math.sin(u) * math.sin(t), C * math.cos(u)]), 0, math.pi, 0, 2 * math.pi, 18, 36),
              color="light", width=0.05, k=(0.35, 0.95))
    c.draw()
    eye, w = np.array(c.cam.eye), (1, 1, 1 / C ** 2)
    m = -1.15  # the meridian of the points x_s
    at = lambda u, t: (math.cos(u) * math.cos(t), math.cos(u) * math.sin(t), C * math.sin(u))
    draw_curve(a, [at(u, m) for u in np.linspace(latitude(0.2), math.pi - latitude(0.2), 121)], eye, w=w, color="series4", width=1.0)
    for s, color in COLORS.items():
        u = latitude(s)
        draw_curve(a, [at(u, t) for t in np.linspace(-math.pi, math.pi, 181)], eye, w=w, color=color, width=1.6 if s == 0 else 1.1)
        if s > 0:
            a.point(at(u, m), r=1.5, color=color)
            a.point(at(u, m + math.pi), r=1.5, color=color)
    a.label(at(latitude(0.2), m), "x_s", pos="below right", size="footnotesize", gap=2)
    a.label(at(latitude(0.2), m + math.pi), "y_s", pos="right", size="footnotesize", gap=4)
    p = Plot(b, (0, 2 * math.pi), (0, 2.75), xlabel="t", W=2.8, H=2.1, xticks=[(math.pi, r"\pi"), (2 * math.pi, r"2\pi")],
             yticks=[(1, "1"), (2, "2"), (HALF, "2.5527")])
    p.path([(0, HALF), (math.pi, HALF)], color="muted", width=0.4, dash="dashed")
    for s, color in COLORS.items():
        q = CURVES[s]
        p.path(q + [(2 * math.pi - t, d) for t, d in q[-2::-1]], color=color, width=1.6 if s == 0 else 1.1)
