"""N5, Chapter 8, fig:harm-opening.

The steady temperature u in the unit disc when the arc 0 < theta < 2 pi/3 of the edge is at 1 and the rest at 0.
With A = 1 and B = e^{2 pi i/3}, u(z) = arg((B - z)/(A - z))/pi - 1/3, with the argument in [0, 2 pi). The level
curve u = c is the arc z = (wA - B)/(w - 1), w = rho e^{i pi (c + 1/3)}, rho > 0, a circle arc through A and B.

The method: the program checks u = c on each level arc, compares u with the Poisson integral at two points, and
checks u(0) = 1/3.
"""

import cmath
import math

from mhb.figlib import HALF, figure

A = 1 + 0j
B = cmath.exp(2j * math.pi / 3)


def u(z):
    t = cmath.phase((B - z) / (A - z)) % (2 * math.pi)
    return t / math.pi - 1 / 3


def poisson(z, n=4000):
    h = 2 * math.pi / 3 / n
    s = sum((1 - abs(z) ** 2) / abs(cmath.exp(1j * h * (k + 0.5)) - z) ** 2 for k in range(n))
    return s * h / (2 * math.pi)


def level(c):
    pts = [B]
    for k in range(801):
        rho = 10 ** (-4 + 8 * k / 800)
        w = rho * cmath.exp(1j * math.pi * (c + 1 / 3))
        pts.append((w * A - B) / (w - 1))
    pts.append(A)
    return pts


LEVELS = [k / 10 for k in range(1, 10)]
CURVES = {c: level(c) for c in LEVELS}
for c, pts in CURVES.items():
    assert all(abs(z) < 1 + 1e-9 for z in pts)
    assert all(abs(u(z) - c) < 1e-9 for z in pts[1:-1] if abs(z - A) > 1e-6 and abs(z - B) > 1e-6)
assert abs(u(0) - 1 / 3) < 1e-12
for z in (0.3 + 0.2j, -0.4 - 0.1j):
    assert abs(poisson(z) - u(z)) < 1e-6
ALT = ("The unit circle with the arc from angle 0 to 120 degrees drawn thick and labelled 1, the rest labelled 0. "
       "Nine arcs of circles join the two ends of the hot arc inside the disc; those near the hot arc are the "
       "level curves of high temperature. The centre is marked with the value one third.")


@figure("n5-harm-opening", size=(HALF, 2.3), aspect="equal", alt=ALT)
def opening(a):
    a.view(-1.25, 1.25, -1.2, 1.25)
    a.circle((0, 0), 1, color="ink", width=0.6)
    a.arc((0, 0), 1, 0, 120, color="series2", width=2.0)
    for c, pts in CURVES.items():
        a.curve([(z.real, z.imag) for z in pts], color="series1", width=0.6)
    a.point((0, 0), r=1.4)
    a.label((0, 0), r"u(0) = \tfrac13", pos="below", size="scriptsize")
    a.label((math.cos(1), math.sin(1)), "1", pos="above right", size="scriptsize", color="series2")
    a.label((math.cos(4), math.sin(4)), "0", pos="below left", size="scriptsize")
