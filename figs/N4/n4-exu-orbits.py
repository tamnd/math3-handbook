"""N4, Chapter 3, fig:exu-orbits. The orbits of the pendulum as level sets of its energy.

H = x2^2/2 - cos x1. For -1 < c < 1 the level set H = c near x1 = 2 pi k is the closed curve
x2 = +-sqrt(2(c + cos x1)) with |x1 - 2 pi k| <= arccos(-c). The level c = 1 joins the saddles (+-pi, 0), and the
levels c > 1 are the rotations x2 = +-sqrt(2(c + cos x1)) over all x1. The program checks that H is constant along
a solution computed by the classical Runge-Kutta method, and that the level c = 1 passes through (+-pi, 0).
"""

import math

import numpy as np
from n4kit import frame, rk4

from mhb.figlib import FULL, figure, style

X1, Y1 = 7.6, 3.2
CLOSED = (-0.8, -0.4, 0.2, 0.7)
ROT = (1.6, 3.0)


def energy(x1, x2):
    return 0.5 * x2 ** 2 - math.cos(x1)


_, XS = rk4(lambda t, x: [x[1], -math.sin(x[0])], [0.0, 1.2], 0.0, 20.0, 4000)
assert max(abs(energy(*p) - energy(0.0, 1.2)) for p in XS) < 1e-7
assert abs(energy(math.pi, 0.0) - 1) < 1e-15


def closed_level(c, k):
    amp = math.acos(-c)
    xs = amp * np.cos(np.linspace(0, math.pi, 300))
    ys = np.sqrt(np.maximum(2 * (c + np.cos(xs)), 0))
    return [(2 * math.pi * k + x, y) for x, y in zip(xs, ys)] + [(2 * math.pi * k + x, -y)
                                                                for x, y in zip(xs[::-1], ys[::-1])]


def open_level(c, sign):
    xs = np.linspace(-X1, X1, 800)
    return [(x, sign * math.sqrt(max(2 * (c + math.cos(x)), 0))) for x in xs]


ALT = ("A wide picture of the plane of x1 and x2. Around each of the points (-2 pi, 0), (0, 0) and (2 pi, 0) lie four "
       "nested closed curves. A curve in the accent colour shaped like a chain of eyes joins the points (-pi, 0) and "
       "(pi, 0), drawn as open circles. Above and below it two wavy curves run across the whole picture. Arrows "
       "point to the right on the upper curves and to the left on the lower ones.")
H_IN = 2.6


@figure("n4-exu-orbits", size=(FULL, H_IN), aspect="equal", alt=ALT)
def orbits(c):
    frame(c, -X1, X1, -Y1, Y1)
    for k in (-1, 0, 1):
        for cl in CLOSED:
            pts = closed_level(cl, k)
            c.path(pts, closed=True, color="ink", width=style.VECTOR)
            top = math.sqrt(2 * (cl + 1))
            c.arrow((2 * math.pi * k - 0.05, top), (2 * math.pi * k + 0.15, top), color="ink")
        c.point((2 * math.pi * k, 0))
    for s in (1, -1):
        c.curve(open_level(1.0, s), color="accent", width=style.CURVE)
        for cl in ROT:
            c.path(open_level(cl, s), color="ink", width=style.VECTOR)
            for x in (-math.pi, math.pi):
                y = s * math.sqrt(2 * (cl + math.cos(x)))
                c.arrow((x - s * 0.15, y), (x + s * 0.15, y), color="ink")
    for x in (-math.pi, math.pi):
        c.point((x, 0), hollow=True, r=2.0)
    c.label((X1, 0), "x_1", pos="below left", color="muted", size="footnotesize", halo=True)
    c.label((0, Y1), "x_2", pos="below right", color="muted", size="footnotesize", halo=True)
