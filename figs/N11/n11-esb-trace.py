"""N11, Chapter 1, fig:esb-trace. Level lines of two harmonic functions in the unit disc.

(a) Boundary values |theta|: u = pi/2 - (4/pi) sum over odd k of r^k cos(k theta)/k^2. On the ray theta it is monotone in
theta for 0 < theta < pi, so a level line is found by bisection in theta for each r.
(b) The jump: u = (2/pi) atan2(2y, 1 - x^2 - y^2). The level line of c is an arc of the circle through (1, 0) and
(-1, 0) with the center (0, -1/tan(pi c/2)). The program checks both, and the energy 14 zeta(3)/pi = 5.357.
"""

import math

from mhb.figlib import FULL, figure


def corner(r, th):
    if r >= 1:
        return abs(th)
    s, rk = 0.0, r
    for k in range(1, 400, 2):
        s += rk * math.cos(k * th) / (k * k)
        rk *= r * r
        if rk < 1e-12:
            break
    return math.pi / 2 - 4 / math.pi * s


def jump(x, y):
    return 2 / math.pi * math.atan2(2 * y, 1 - x * x - y * y)


ZETA3 = sum(1 / k ** 3 for k in range(1, 20000))
assert abs(14 * ZETA3 / math.pi - 5.357) < 1e-3
assert abs(corner(0.9999, 1.0) - 1.0) < 1e-2


def level_a(c):
    """The upper half of the level line u = c, from the boundary to the axis."""
    pts = [(math.cos(c), math.sin(c))]
    for i in range(1, 400):
        r = 1 - i / 400
        lo, hi = corner(r, 0.0), corner(r, math.pi)
        if not lo < c < hi:
            break
        a, b = 0.0, math.pi
        for _ in range(45):
            m = (a + b) / 2
            a, b = (m, b) if corner(r, m) < c else (a, m)
        pts.append((r * math.cos(a), r * math.sin(a)))
    # the point on the axis
    a, b = -1.0, 1.0
    for _ in range(45):
        m = (a + b) / 2
        v = corner(abs(m), 0.0 if m >= 0 else math.pi)
        a, b = (m, b) if v > c else (a, m)
    return pts + [(a, 0.0)]


def level_b(c):
    """The arc in the disc from (1, 0) to (-1, 0) where u = c, for 0 < c < 1."""
    m = math.tan(math.pi * c / 4)       # the point (0, m) has the value (2/pi) 2 atan m
    y0 = (m * m - 1) / (2 * m)
    rad = m - y0
    half = math.atan2(1, -y0)
    return [(rad * math.sin(half * (1 - i / 60)), y0 + rad * math.cos(half * (1 - i / 60))) for i in range(121)]


for c in (0.25, 0.5, 0.75):
    assert all(abs(jump(x, y) - c) < 1e-6 for x, y in level_b(c)[5:-5:7])

CIRCLE = [(math.cos(2 * math.pi * i / 240), math.sin(2 * math.pi * i / 240)) for i in range(241)]
ALT = ("Two discs with level lines. (a) Curves that cross the disc from the upper to the lower half of the circle, with "
       "about equal distances. They are bent near the left and the right end of the disc. (b) Arcs that all run from the "
       "right end to the left end of the horizontal diameter, which is one of them. They crowd together at the two ends. "
       "The upper half of the circle is marked 1, the lower half -1.")


@figure("n11-esb-trace", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.view(-1.3, 1.3, -1.25, 1.25)
    for i in range(1, 10):
        pts = level_a(math.pi * i / 10)
        one.path(pts + [(x, -y) for x, y in reversed(pts[:-1])], color="accent", width=0.8)
    one.path(CIRCLE, color="ink", width=1.4)
    one.label((1, 0), "0", pos="right", size="footnotesize", gap=3)
    one.label((-1, 0), r"\pi", pos="left", size="footnotesize", gap=3)
    one.label((0, 1), r"\tfrac{\pi}{2}", pos="above", size="footnotesize", gap=3)
    for i in range(1, 8):
        arc = level_b(i / 8)
        two.path(arc, color="accent", width=0.8)
        two.path([(x, -y) for x, y in arc], color="accent", width=0.8)
    two.segment((-1, 0), (1, 0), color="accent", width=0.8)
    two.path(CIRCLE, color="ink", width=1.4)
    two.label((0, 1), "1", pos="above", size="footnotesize", gap=3)
    two.label((0, -1), "-1", pos="below", size="footnotesize", gap=3)
    for x in (-1, 1):
        two.point((x, 0), color="ink", r=1.8)
