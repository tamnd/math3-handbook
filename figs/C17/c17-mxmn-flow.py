"""C17, Chapter 5, fig:mxmn-flow. The gradient flow of f(x) = |x1| + x2^2/2.

The flow is u1(t) = sign(x1) max(|x1| - t, 0) and u2(t) = x2 e^(-t). It solves u'(t) in -df(u(t)) with the
element of least norm: while u1 != 0 we have u' = (-sign u1, -u2), and after the time |x1| we have u1 = 0 and
u' = (0, -u2), and 0 is the least-norm choice in [-1, 1] for the first entry. The curve meets the axis
x1 = 0 at the time |x1| in the point (0, x2 e^(-|x1|)). The level sets f = c are the curves
|x1| = c - x2^2/2. Along each path f decreases.
"""

import numpy as np

from mhb.figlib import FULL, figure

STARTS = [(2.0, 1.6), (-1.7, 1.9), (1.3, -1.8), (-2.0, -1.0), (0.6, 2.0)]
LEVELS = (0.5, 1.0, 1.5, 2.0)


def u(x, t):
    return (float(np.sign(x[0]) * max(abs(x[0]) - t, 0.0)), x[1] * np.exp(-t))


def f(p):
    return abs(p[0]) + 0.5 * p[1] ** 2


PATHS = []
for x in STARTS:
    ts = np.linspace(0, abs(x[0]) + 3.0, 241)
    pts = [u(x, t) for t in ts]
    vals = [f(p) for p in pts]
    assert all(vals[i + 1] <= vals[i] + 1e-12 for i in range(len(vals) - 1))
    hit = u(x, abs(x[0]))
    assert abs(hit[0]) < 1e-12 and abs(hit[1] - x[1] * np.exp(-abs(x[0]))) < 1e-12
    # u' = (-sign u1, -u2) before the hit, by a centred difference
    t = abs(x[0]) / 2
    d = [(a - b) / 2e-6 for a, b in zip(u(x, t + 1e-6), u(x, t - 1e-6))]
    assert abs(d[0] + np.sign(x[0])) < 1e-6 and abs(d[1] + u(x, t)[1]) < 1e-5
    PATHS.append(pts)

ALT = ("Nested level curves of f, each made of two parabolic arcs that meet on the vertical axis. Five dots "
       "lie at different places in the plane. From each dot an accent curve runs toward the vertical axis "
       "and bends down or up as it goes; when it reaches the axis it moves along the axis to the origin.")


@figure("c17-mxmn-flow", size=(FULL, 2.8), alt=ALT)
def flow(c):
    c.view(-2.4, 2.4, -2.1, 2.3)
    c.segment((-2.3, 0), (2.3, 0), color="muted", width=0.4)
    c.segment((0, -2.05), (0, 2.2), color="muted", width=0.4)
    for lev in LEVELS:
        s = np.sqrt(2 * lev)
        ys = np.linspace(-s, s, 121)
        c.curve([(lev - y * y / 2, y) for y in ys] + [(-(lev - y * y / 2), y) for y in ys[::-1]] + [(lev - s * s / 2, -s)],
                color="muted", width=0.5)
    for x, pts in zip(STARTS, PATHS):
        c.curve(pts, color="accent")
        k = round(240 * 0.45 * abs(x[0]) / (abs(x[0]) + 3.0))  # before the hit, where the curve is smooth
        c.arrow(pts[k], pts[k + 2], color="accent", width=1.0)
        c.point(x, r=1.6)
    c.point((0, 0), r=1.6, hollow=True)
    c.label((0, 0), "0", pos="below right", gap=3)
