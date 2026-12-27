"""N24, Chapter 9, fig:whop-mixed. Level lines of u(x, y) = exp(-x) erfc(sqrt(r - x)), r = sqrt(x^2 + y^2).

With s = sqrt(r - x) the level line u = c has x = log(erfc(s)/c) and y = s sqrt(2x + s^2). The program checks the equation
u_xx + u_yy = u with differences, both boundary conditions, and the values on the lines.
"""

import math

from mhb.figlib import FULL, figure


def u(x, y):
    return math.exp(-x) * math.erfc(math.sqrt(max(math.hypot(x, y) - x, 0)))


for _x, _y in ((0.4, 0.8), (-0.7, 0.5), (1.5, 0.3)):
    _h = 1e-3
    _d = (u(_x + _h, _y) + u(_x - _h, _y) + u(_x, _y + _h) + u(_x, _y - _h) - 4 * u(_x, _y)) / _h ** 2
    assert abs(_d - u(_x, _y)) < 1e-4
assert abs(u(0.8, 0) - math.exp(-0.8)) < 1e-12 and abs(u(-0.8, 1e-5) - u(-0.8, 0)) < 1e-9


def end(c):
    """The value s > 0 with 2x + s^2 = 0, where the line u = c comes to the insulated part."""
    a, b = 0.0, 4.0
    while b - a > 1e-13:
        m = (a + b) / 2
        a, b = (m, b) if 2 * math.log(math.erfc(m) / c) + m * m > 0 else (a, m)
    return a


def level(c, n=160):
    top, out = end(c), []
    for i in range(n + 1):
        s = top * math.sin(math.pi / 2 * i / n)
        x = math.log(math.erfc(s) / c)
        out.append((x, s * math.sqrt(max(2 * x + s * s, 0))))
    return out


LEVELS = [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]
for _c in LEVELS:
    _line = level(_c)
    assert all(abs(u(*p) - _c) < 1e-6 for p in _line)
    (_x0, _y0), (_x1, _y1) = _line[-2], _line[-1]
    assert _x1 < 0 and abs(_y1) < 1e-5 and abs(_x1 - _x0) < 0.05 * abs(_y1 - _y0)     # at a right angle

ALT = ("The upper half-plane. The left part of its edge is insulated and the right part has the given value e to the minus x. Nine "
       "curves for the values 0.9 to 0.1 start on the right part and go around the point 0 to the left part, which they meet at "
       "right angles. Left of the point 0 the curves for large values are close together.")


@figure("n24-whop-mixed", size=(FULL * 0.85, 1.85), alt=ALT)
def mixed(c):
    c.view(-1.75, 3.1, -0.42, 1.5)
    for v in LEVELS:
        pts = level(v)
        c.curve(pts, color="series1", width=1.0)
        if v in (0.8, 0.6, 0.4, 0.2, 0.1):
            c.label((pts[0][0], 0), f"{v}", pos="below", size="tiny", gap=3)
    c.segment((-1.75, 0), (0, 0), color="ink", width=2.0)
    c.segment((0, 0), (3.1, 0), color="series2", width=2.0)
    c.point((0, 0), color="ink", r=1.8)
    c.label((0, 0), "0", pos="below", size="scriptsize", gap=3)
    c.label((-1.0, 0), r"\partial u / \partial y = 0", pos="below", size="footnotesize", gap=4)
    c.label((2.75, 0), r"u = e^{-x}", pos="below", size="footnotesize", color="series2", gap=4)
