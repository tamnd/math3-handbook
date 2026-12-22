"""G7, Chapter 11, fig:cubs-five-planes. A line l of a smooth cubic surface, its five tritangent planes and the ten lines.

The line l is z = w = 0, and it is drawn as the vertical axis. The program chooses five planes at equal angles and builds
a form F = a x^2 + c y^2 + d x + e y + f with b = 0 whose Delta is 0 for these planes. It checks that the ten lines lie on
the surface and that the surface has 27 lines.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _cubs import real_lines  # noqa: E402

from mhb.figlib import figure, tint  # noqa: E402

DEG = (-72, -36, 0, 36, 72)
TH = np.radians(DEG)
A, B, KAPPA = 0.52, 0.145, -0.02
poly = np.polynomial.polynomial
# Forms in (z, w) are lists of coefficients by the power of w. The plane i is z sin - w cos = 0.
a, c = np.array([1.0, 0.0]), np.array([-A, -B])
D0 = np.array([KAPPA])
for t in TH:
    D0 = poly.polymul(D0, [np.sin(t), -np.cos(t)])
at = lambda f, z, w: sum(k * z ** (len(f) - 1 - i) * w ** i for i, k in enumerate(f))
d2 = np.sqrt(-at(D0, 0, 1) / at(c, 0, 1))                          # Delta = -c d^2 where a = 0
e_ = np.sqrt(-at(D0, B, -A) / B)                                    # Delta = -a e^2 where c = 0
d = np.array([0.25, 0.1, d2])
e1, e2 = 0.12, 0.2
e = np.array([(e_ - e1 * B * -A - e2 * A * A) / B ** 2, e1, e2])
f4 = poly.polyadd(D0, poly.polyadd(poly.polymul(a, poly.polymul(e, e)), poly.polymul(c, poly.polymul(d, d))))
f, rest = poly.polydiv(np.trim_zeros(f4, "b"), 4 * np.trim_zeros(poly.polymul(a, c), "b"))
assert np.abs(rest).max() < 1e-9 and len(f) <= 4


def F(v):
    x, y, z, w = v
    return at(a, z, w) * x * x + at(c, z, w) * y * y + at(d, z, w) * x + at(e, z, w) * y + at(np.append(f, [0] * (4 - len(f))), z, w)


LINES = []                                                          # the plane, a point on l, the slope
for i, t in enumerate(TH):
    z, w = np.cos(t), np.sin(t)
    q = [at(k, z, w) for k in (a, c, d, e)]
    h = np.sqrt(-q[1] / q[0])
    s, u = -q[2] / q[0], q[3] / (q[0] * h)                          # the sum and the difference of the slopes
    for sign, m in ((1, (s - u) / 2), (-1, (s + u) / 2)):
        assert all(abs(F((sign * h + m * r, 1, r * z, r * w))) < 1e-9 for r in np.linspace(-2, 2, 7))
        LINES.append((i, sign * h, m))
assert len(real_lines(F, (1, 0, 0, 0), (0, 1, 0, 0))) >= 11          # this also checks that there are 27 complex lines
R, H = 1.15, 1.45
place = lambda i, r, h: np.array([r * np.cos(TH[i]), r * np.sin(TH[i]), h])

ALT = ("Five upright planes in pale colours that all contain one thick vertical line, like the pages of an open book. In "
       "each plane two thinner coloured lines cross the vertical line in two different points.")


@figure("g7-cubs-five-planes", size=(4.4, 3.5), view=(18, 24), alt=ALT)
def five_planes(cv):
    for i in range(5):
        cv.polygon3([place(i, -R, -H), place(i, R, -H), place(i, R, H), place(i, -R, H)], fill="light", k=0.72,
                    opacity=0.75, edge="muted")
    for i, h, m in LINES:
        cv.segment3(place(i, -R, h - m * R), place(i, R, h + m * R), color="accent", width=1.3)
    cv.segment3((0, 0, -H - 0.2), (0, 0, H + 0.2), color="ink", width=2.0)
    cv.label((0, 0, H + 0.2), "l", pos="above")
