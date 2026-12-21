"""N4, Chapter 1, fig:foe-isoclines. The isoclines of y' = t^2 + y^2 and one solution.

The isocline of slope c > 0 is the circle t^2 + y^2 = c. The figure draws the circles of radius 1/2, 1, 3/2 and 2
(slopes 1/4, 1, 9/4 and 4) and, at 16 points of each circle, a short segment with the slope c of that circle. The
solution through (0, 0) is computed by the classical Runge-Kutta method with the step 1/1000 in both directions
and is cut at |y| = 2.4. The program checks that the segments on a circle have the slope of the field at their
points, and that the solution is odd: y(-t) = -y(t), since the field is unchanged by (t, y) -> (-t, -y).
"""

import math

from mhb.figlib import HALF, figure, style

RADII = (0.5, 1.0, 1.5, 2.0)


def f(t, y):
    return t * t + y * y


def step(t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def run(h, lim=2.4):
    t, y, pts = 0.0, 0.0, [(0.0, 0.0)]
    while abs(y) < lim:
        y = step(t, y, h)
        t += h
        pts.append((t, y))
    return pts


FWD = run(1e-3)
BWD = run(-1e-3)
assert all(abs(a[1] + b[1]) < 1e-9 for a, b in zip(FWD, BWD))
for r in RADII:
    for k in range(16):
        a = 2 * math.pi * k / 16
        assert abs(f(r * math.cos(a), r * math.sin(a)) - r * r) < 1e-12

ALT = ("Four circles about the origin, of radius one half, one, three halves and two. On each circle short "
       "segments all have the same slope: nearly flat on the smallest circle, steep on the largest. A curve "
       "through the origin is flat there and climbs steeply to the upper right and falls to the lower left.")
H_IN = 2.5


@figure("n4-foe-isoclines", size=(HALF, H_IN), alt=ALT)
def isoclines(c):
    c.view(-2.6, 2.9, -2.6, 2.8)
    c.axes(-2.4, 2.4, -2.4, 2.4, xlabel="t", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], halo=True)
    for r in RADII:
        c.circle((0, 0), r, color="muted", width=style.CONSTR, dash="dashed")
        s = r * r
        n = math.hypot(1, s)
        dt, dy = 0.16 / n, 0.16 * s / n
        for k in range(16):
            a = 2 * math.pi * (k + 0.5) / 16
            t, y = r * math.cos(a), r * math.sin(a)
            c.segment((t - dt, y - dy), (t + dt, y + dy), color="ink", width=style.VECTOR)
    c.curve(BWD[::-1] + FWD[1:], color="accent")
