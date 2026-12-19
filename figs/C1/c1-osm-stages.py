"""C1, Chapter 10, fig:osm-stages. One step of the classical Runge-Kutta method with h = 1 for y' = t - y^2 from
y(0) = 1, drawn on the direction field. The four slopes are k1 = f(0, 1), k2 = f(1/2, 1 + k1/2),
k3 = f(1/2, 1 + k2/2) and k4 = f(1, 1 + k3); the step goes from y_0 = 1 along the weighted mean
(k1 + 2 k2 + 2 k3 + k4)/6. The program checks the stage values against hand arithmetic, and checks that y_1 = 0.81897
is within 0.015 of the solution 0.83338 at t = 1 (from 1000 RK4 steps)."""

import math

from _osm import rk4, solve
from mhb.figlib import WIDE, figure

f = lambda t, y: t - y * y
H, Y0 = 1.0, 1.0
K1 = f(0, Y0)
S2 = (0.5, Y0 + H / 2 * K1)
K2 = f(*S2)
S3 = (0.5, Y0 + H / 2 * K2)
K3 = f(*S3)
S4 = (1.0, Y0 + H * K3)
K4 = f(*S4)
Y1 = Y0 + H / 6 * (K1 + 2 * K2 + 2 * K3 + K4)
assert (K1, S2[1], K2, S3[1], K3, S4[1]) == (-1.0, 0.5, 0.25, 1.125, -0.765625, 0.234375)
assert abs(K4 - 0.945068359375) < 1e-15 and abs(Y1 - 0.8189697265625) < 1e-15, (K4, Y1)
SOL = solve(rk4, lambda t, y: t - y * y, 0, [1.0], 1e-3, 1000)[:, 0]
assert abs(SOL[-1] - 0.8333834) < 1e-6 and abs(SOL[-1] - Y1) < 0.015, SOL[-1]

ALT = ("The direction field of y' = t - y^2 for t from 0 to 1.1 and y from 0 to 1.3, drawn as short grey strokes. The "
       "accent curve is the solution from (0, 1), which falls to about 0.83 at t = 1. Four black dots mark the points "
       "where the four slopes are taken: (0, 1), (0.5, 0.5), (0.5, 1.125) and (1, 0.23), each with a short black "
       "stroke of its slope k1 = -1, k2 = 0.25, k3 = -0.77 and k4 = 0.95. A dashed line goes from (0, 1) to the new "
       "value 0.819 at t = 1, close to the solution.")


def stroke(c, p, k, length, **kw):
    d = length / math.hypot(1, k)
    c.segment((p[0] - d, p[1] - d * k), (p[0] + d, p[1] + d * k), **kw)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-osm-stages", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def plot(c):
    halo_axes(c, 0, 1.15, 0, 1.35, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    for i in range(12):
        for j in range(1, 14):
            t, y = 0.05 + 0.1 * i, 0.1 * j
            stroke(c, (t, y), f(t, y), 0.025, color="light", width=0.5)
    c.polyline([(i * 1e-3, v) for i, v in enumerate(SOL)], color="accent", width=1.2)
    c.segment((0, Y0), (1, Y1), color="ink", width=0.6, dash="dashed")
    for k, (p, s, pos) in enumerate((((0, Y0), K1, "above right"), (S2, K2, "below"), (S3, K3, "above"),
                                      (S4, K4, "below right"))):
        stroke(c, p, s, 0.07, color="ink", width=1.2)
        c.point(p, r=1.5)
        c.label(p, f"k_{k + 1}", pos=pos, size="footnotesize", gap=5)
    c.point((1, Y1), r=1.5, hollow=True)
    c.label((1, Y1), "y_1", pos="right", size="footnotesize", gap=4)
