"""A4, Chapter 4, fig:ufd-division-gaussian. Division with remainder of 11 + 3i by 1 + 8i in Z[i].

Left: the exact quotient a/b = (35 - 85i)/65, about 0.54 - 1.31i, among the lattice points, with the nearest lattice
point q = 1 - i and the unit square of points that round to q. Right: the remainder r = a - q b = 2 - 4i inside the
disc of radius |b|/sqrt(2) around 0, with N(r) = 20 <= 65/2. The program computes q by rounding each coordinate, as
alg:ufd-gaussian-divmod does, and checks a = q b + r and the bound.
"""

import math

from mhb.figlib import FULL, figure, style

A, B = complex(11, 3), complex(1, 8)
X = A * B.conjugate()
N = int((B * B.conjugate()).real)
assert X == complex(35, -85) and N == 65


def nearest(x, n):
    return math.floor((2 * x + n) / (2 * n))


Q = complex(nearest(int(X.real), N), nearest(int(X.imag), N))
R = A - Q * B
assert Q == complex(1, -1) and R == complex(2, -4)
assert R.real ** 2 + R.imag ** 2 == 20 <= N / 2
QUO = A / B
assert abs(QUO - Q) <= math.sqrt(2) / 2

ALT = ("Two panels. Left: lattice points with coordinates from -1 to 2 and from -3 to 1. A hollow dot marks a/b "
       "near 0.54 - 1.31i, inside a shaded unit square centred at the lattice point q = 1 - i, and an arrow goes "
       "from a/b to q. Right: a disc around the origin of radius root 65 over root 2, with the points b = 1 + 8i on "
       "a circle of radius root 65 and the remainder r = 2 - 4i inside the disc.")


@figure("a4-ufd-division-gaussian", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def division(left, right):
    c = left
    c.path([(-1.5, 0), (2.6, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -3.3), (0, 1.5)], color="muted", width=style.AXIS, arrow="->")
    qx, qy = Q.real, Q.imag
    c.region([(qx - 0.5, qy - 0.5), (qx + 0.5, qy - 0.5), (qx + 0.5, qy + 0.5), (qx - 0.5, qy + 0.5)],
             color="accent", edge="accent")
    for a in range(-1, 3):
        for b in range(-3, 2):
            c.point((a, b), r=1.3, color="muted")
    c.point((qx, qy), r=2.2, color="accent")
    c.label((qx, qy - 0.5), "q = 1 - i", pos="below", color="accent")
    p = (QUO.real, QUO.imag)
    c.point(p, r=2.2, hollow=True)
    c.label(p, "a/b", pos="left", gap=3.8, halo=True)
    c.arrow(p, (qx - 0.06, qy + 0.04), width=style.CTRL)
    c = right
    rb = math.sqrt(N)
    c.path([(-rb - 0.6, 0), (rb + 1.0, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -rb - 0.6), (0, rb + 1.0)], color="muted", width=style.AXIS, arrow="->")
    c.circle((0, 0), rb, color="muted", width=style.CTRL, dash="dashed")
    c.circle((0, 0), rb / math.sqrt(2), color="accent", width=style.CTRL, fill=None)
    c.region([(rb / math.sqrt(2) * math.cos(t / 36 * math.pi), rb / math.sqrt(2) * math.sin(t / 36 * math.pi))
              for t in range(72)], color="accent")
    c.point((B.real, B.imag), "b = 1 + 8i", pos="above right", r=2.2)
    c.point((R.real, R.imag), r=2.2, color="accent")
    c.label((R.real, R.imag), "r = 2 - 4i", pos="right", color="accent", gap=3.8, halo=True)
    c.arrow((0, 0), (R.real, R.imag), color="accent", width=style.CTRL)
