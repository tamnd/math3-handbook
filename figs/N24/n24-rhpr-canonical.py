"""N24, Chapter 8, fig:rhpr-canonical. The argument of the canonical solution for G(t) = t^2 e^{t + 1/t}.

X(z) = e^z inside the unit circle and X(z) = z^{-2} e^{-1/z} outside. Inside the argument is Im z. Outside, for
z = r e^{ic}, it is -2c + sin(c)/r. The program checks X^+ = G X^- and finds the curves with Newton steps in c.
"""

import cmath
import math

from mhb.figlib import FULL, figure

STEP = math.pi / 6
R = 3.2


def outside(z):
    return z ** -2 * cmath.exp(-1 / z)


for _i in range(12):
    _t = cmath.exp(0.5j * _i + 0.1j)
    assert abs(cmath.exp(_t) - _t ** 2 * cmath.exp(_t + 1 / _t) * outside(_t)) < 1e-12


def angle(level, r):
    """The c with -2c + sin(c)/r = level. The left side has the slope -2 + cos(c)/r < 0 for r >= 1."""
    c = -level / 2
    for _ in range(60):
        c -= (-2 * c + math.sin(c) / r - level) / (-2 + math.cos(c) / r)
    assert abs(-2 * c + math.sin(c) / r - level) < 1e-12
    return c


OUT = []
for _k in range(-12, 12):
    _pts = []
    for _j in range(61):
        _r = 1 + (R - 1) * _j / 60
        _z = cmath.rect(_r, angle(_k * STEP, _r))
        _pts.append((_z.real, _z.imag))
        assert abs(cmath.exp(1j * _k * STEP) - outside(_z) / abs(outside(_z))) < 1e-9
    OUT.append(_pts)
assert len(OUT) == 24

ALT = ("The unit circle with three horizontal lines inside it. Outside, 24 curves start at the circle and run to the edge of the "
       "picture. They are nearly rays, and at the start they bend. Near the point 1 they are far from each other on the circle, "
       "and near the point -1 they are close together.")


@figure("n24-rhpr-canonical", size=(FULL * 0.72, 3.0), alt=ALT)
def canonical(c):
    c.view(-R, R, -R, R)
    c.region([(math.cos(2 * math.pi * i / 120), math.sin(2 * math.pi * i / 120)) for i in range(120)], color="series1", k=0.88)
    for k in (-1, 0, 1):
        y = k * STEP
        x = math.sqrt(1 - y * y)
        c.segment((-x, y), (x, y), color="series1", width=1.1)
    for pts in OUT:
        c.polyline(pts, color="series2", width=0.9)
    c.circle((0, 0), 1, color="ink", width=1.2)
