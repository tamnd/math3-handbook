"""N24, Chapter 2, fig:fdet-resolvent. The resolvent kernel R(x, 0.3; z) of the kernel min(x, y) - xy.

With w = sqrt(z), R = sin(w x) sin(w (1 - y))/(w sin w) for x < y, and symmetric. The program checks the equation
R(x, y) = k(x, y) + z times the integral of k(x, s) R(s, y) over s, and that the slope falls by 1 at x = y.
"""

import math

from mhb.figlib import FULL, figure

Y = 0.3


def k(x, y):
    return min(x, y) - x * y


def r(x, z, y=Y):
    if z == 0:
        return k(x, y)
    w, a, b = math.sqrt(z), min(x, y), max(x, y)
    return math.sin(w * a) * math.sin(w * (1 - b)) / (w * math.sin(w))


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


for _z in (5, 20):
    for _x in (0.1, 0.3, 0.55, 0.9):
        _c = sorted({0.0, _x, Y, 1.0})
        _s = sum(simpson(lambda s: k(_x, s) * r(s, _z), p, q) for p, q in zip(_c, _c[1:]))
        assert abs(r(_x, _z) - k(_x, Y) - _z * _s) < 1e-8
for _z in (0, 5, 20):
    _h = 1e-6
    assert abs((r(Y + _h, _z) + r(Y - _h, _z) - 2 * r(Y, _z)) / _h + 1) < 1e-4
assert abs(r(Y, 5) - 0.3533) < 5e-4 and abs(r(Y, 0) - 0.21) < 1e-12 and abs(r(0.65, 20) + 0.224) < 1e-3
assert -0.003 < min(r(j / 100, 20) for j in range(31)) <= max(r(j / 100, 20) for j in range(31)) <= 0

ALT = ("Three curves over x from 0 to 1, all 0 at both ends, with a corner at x = 0.3. The solid curve for 5 rises "
       "to about 0.35 at the corner and falls to 0 at x = 1. The dotted curve for 0 rises to 0.21 at the corner and "
       "falls on a straight line. The dashed curve for 20 stays very close to 0 up to x = 0.3 and then goes down to "
       "about -0.22 near x = 0.65.")


@figure("n24-fdet-resolvent", size=(FULL * 0.82, 2.5), aspect="auto", alt=ALT)
def resolvent(c):
    c.axes(0, 1, -0.28, 0.4, xlabel="", ylabel=r"R(x, 0.3; \lambda)", xticks=[], yticks=[-0.2, 0.2, 0.4],
           over=0.04, zero="0")
    c.segment((Y, -0.28), (Y, 0.4), color="muted", width=0.5)
    c.label((Y, -0.28), "x = 0.3", pos="below", size="footnotesize", gap=2.6)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.5)
    c.label((1.04, 0), "x", pos="right", gap=2)
    for z, col, dash in ((5, "series1", "solid"), (20, "series2", "dashed"), (0, "series3", "dotted")):
        for p, q in ((0, Y), (Y, 1)):
            c.function(lambda x, z=z: r(x, z), p, q, n=120, color=col, width=1.2, dash=dash)
    c.label((0.55, r(0.55, 5)), r"\lambda = 5", pos="above right", size="scriptsize", color="series1", gap=3)
    c.label((0.13, r(0.13, 0)), r"\lambda = 0", pos="below right", size="scriptsize", color="series3", gap=2)
    c.label((0.65, r(0.65, 20)), r"\lambda = 20", pos="below", size="scriptsize", color="series2", gap=3)
