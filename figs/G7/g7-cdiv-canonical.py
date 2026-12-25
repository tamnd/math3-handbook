"""G7, Chapter 8, fig:cdiv-canonical. A smooth plane quartic with four ovals and a line that meets it in four real points.

The quartic is 144(x^4 + y^4) + 350 x^2 y^2 - 225(x^2 + y^2) + 81 = 0. It is a quadratic form in the squares of the
coordinates with the matrix A below. At a singular point the vector of squares with support S is in the kernel of the
block A_S. All these blocks have a determinant that is not 0, so the quartic is smooth over the complex numbers.
"""

import itertools
import math

from mhb.figlib import WIDE, figure, style

A = [[288, 350, -225], [350, 288, -225], [-225, -225, 162]]


def det(m):
    return m[0][0] if len(m) == 1 else sum((-1)**j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]])
                                           for j in range(len(m)))


for n in (1, 2, 3):
    for s in itertools.combinations(range(3), n):
        assert det([[A[i][j] for j in s] for i in s]) != 0


def F(x, y):
    return 144 * (x**4 + y**4) + 350 * x * x * y * y - 225 * (x * x + y * y) + 81


def radii(t):
    q = 144 * (math.cos(t)**4 + math.sin(t)**4) + 350 * (math.cos(t) * math.sin(t))**2
    r = math.sqrt(max(225**2 - 324 * q, 0))
    return math.sqrt((225 - r) / (2 * q)), math.sqrt((225 + r) / (2 * q))


TMAX = math.asin(math.sqrt((225**2 / 324 - 144) / 62 * 4)) / 2       # the ovals end where the square root is 0
U, V = (0.95, 0.09), (0.13, 0.93)                                     # the line goes through U and V


def on(s):
    return (U[0] + s * (V[0] - U[0]), U[1] + s * (V[1] - U[1]))


ROOTS = []
for i in range(-1000, 3000):
    a, b = i / 1500 + 1e-7, (i + 1) / 1500 + 1e-7
    if F(*on(a)) * F(*on(b)) < 0:
        for _ in range(50):
            m = (a + b) / 2
            a, b = (m, b) if F(*on(a)) * F(*on(m)) > 0 else (a, m)
        ROOTS.append(on(a))
assert len(ROOTS) == 4 and all(abs(F(*p)) < 1e-9 for p in ROOTS)

ALT = ("Four ovals of a plane quartic, one on each side of the center. A line goes through the right oval and the upper oval "
       "and has four marked points on the curve.")


@figure("g7-cdiv-canonical", size=(WIDE * 0.62, 2.4), alt=ALT)
def canonical(c):
    c.view(-1.25, 1.25, -1.15, 1.2)
    c.line(U, V, color="accent", width=style.VECTOR)
    n = 90
    ts = [TMAX * math.sin(math.pi / 2 * (-1 + 2 * i / n)) for i in range(n + 1)]
    loop = [(radii(t)[1], t) for t in ts] + [(radii(t)[0], t) for t in reversed(ts)]
    for k in range(4):
        c.polygon([(r * math.cos(t + k * math.pi / 2), r * math.sin(t + k * math.pi / 2)) for r, t in loop], color="ink",
                  width=style.CURVE)
    for p in ROOTS:
        assert abs(F(*p)) < 1e-9
        c.point(p, color="accent")
