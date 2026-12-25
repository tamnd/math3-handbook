"""N9, Chapter 2, fig:pfo-flow. A row of particles carried by a rotation with shear.

The velocity is b(x) = omega(|x|)(-x2, x1) with omega(r) = 2/(1 + r^2). A particle at (r, 0) is at the time t at the
angle omega(r) t of the circle of radius r. The program checks this formula against 400 Runge-Kutta steps.
"""

import math

from mhb.figlib import FULL, figure


def omega(r):
    return 2 / (1 + r * r)


def place(r, t):
    return (r * math.cos(omega(r) * t), r * math.sin(omega(r) * t))


def b(p):
    w = omega(math.hypot(*p))
    return (-w * p[1], w * p[0])


def rk4(p, t, n=400):
    s = t / n
    for _ in range(n):
        k1 = b(p)
        k2 = b((p[0] + s / 2 * k1[0], p[1] + s / 2 * k1[1]))
        k3 = b((p[0] + s / 2 * k2[0], p[1] + s / 2 * k2[1]))
        k4 = b((p[0] + s * k3[0], p[1] + s * k3[1]))
        p = tuple(p[i] + s / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in (0, 1))
    return p


RADII = [0.25 * i for i in range(13)]
for r in RADII:
    assert math.dist(rk4((r, 0.0), 3.0), place(r, 3.0)) < 1e-6

ALT = ("Three panels with faint circles about the origin and thirteen dots joined by a curve. At t = 0 the dots lie "
       "on the segment from (0, 0) to (3, 0). At t = 1 the inner dots have turned further than the outer ones and "
       "the curve goes up from the origin and then bends to the right. At t = 3 the curve is a spiral with about one "
       "turn near the center.")


@figure("n9-pfo-flow", size=(FULL * 0.95, 1.95), panels=3, alt=ALT)
def flow(*panels):
    for c, t in zip(panels, (0, 1, 3)):
        c.view(-3.2, 3.2, -3.2, 3.2)
        for r in (1, 2, 3):
            c.circle((0, 0), r, color="muted", width=0.4)
        c.curve([place(3 * i / 300, t) for i in range(301)], color="series1", width=0.9)
        for r in RADII:
            c.point(place(r, t), color="series2", r=1.3)
        c.caption = f"$t = {t}$"
