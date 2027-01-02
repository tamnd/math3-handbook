"""G11, Chapter 3, fig:thsm-zeros. A section of a plane bundle over a surface, with two zeros of opposite signs.

In a trivialization over a patch of the surface the section is the map F(z) = (z + 1) conj(z - 1), with R^2 = C. It has the
zeros -1 and 1. Near -1 it is -2 (z + 1) plus terms of order 2, a complex linear map with a positive determinant, so the arrows
turn once in the positive sense round -1. Near 1 it is 2 conj(z - 1) plus terms of order 2, with a negative determinant, so the
arrows turn once in the negative sense. The arrows are F / |F|, at the points of a grid. The program checks the two zeros and
the winding numbers 1 and -1 on small circles.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def F(z):
    return (z + 1) * (z - 1).conjugate()


def winding(c, r, n=400):
    total, prev = 0.0, F(c + r)
    for k in range(1, n + 1):
        cur = F(c + r * cmath.exp(2j * math.pi * k / n))
        total += cmath.phase(cur / prev)
        prev = cur
    return round(total / (2 * math.pi))


assert F(-1) == 0 and F(1) == 0
assert winding(-1, 0.3) == 1 and winding(1, 0.3) == -1 and winding(0, 2.5) == 0
X0, X1, Y0, Y1 = -2.3, 2.3, -1.35, 1.35
GRID = [complex(x, y) for x in np.linspace(-2.0, 2.0, 11) for y in np.linspace(-1.05, 1.05, 7)]
assert all(abs(F(z)) > 1e-9 for z in GRID)                  # no grid point is a zero
LEN = 0.27

ALT = ("Two panels. On the left, a rounded rectangle, a patch of the surface M, filled with short arrows of the same length on a "
       "grid. There are two points where the section is zero. Round the left point the arrows turn once counterclockwise, and "
       "round the right point they turn once clockwise. On the right, the same rectangle with only the two points, marked plus "
       "one on the left and minus one on the right: they form the set Z.")


def patch(a):
    a.rounded_rect(X0, Y0, X1, Y1, 0.35, color="ink", width=0.8)
    a.label((X1, Y1), "M", pos="above right", gap=1)


@figure("g11-thsm-zeros", size=(FULL, 2.1), panels=2, alt=ALT)
def zeros(a, b):
    patch(a)
    for z in GRID:
        f = F(z)
        u = LEN * f / abs(f)
        p = np.array([z.real, z.imag]) - 0.5 * np.array([u.real, u.imag])
        a.arrow(p, p + np.array([u.real, u.imag]), color="accent", width=0.6)
    a.point((-1, 0), color="ink")
    a.point((1, 0), color="ink")
    patch(b)
    b.point((-1, 0), "+1", pos="above", gap=3)
    b.point((1, 0), "-1", pos="above", gap=3)
    b.label((0, 0), "Z", pos="below", color="muted", gap=6)
