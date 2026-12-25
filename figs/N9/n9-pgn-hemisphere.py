"""N9, Chapter 4, fig:pgn-hemisphere. The temperature in the unit ball with a hot upper half of the surface.

u = 1/2 + sum over odd l of (P_(l-1)(0) - P_(l+1)(0))/2 * s^l P_l(cos t) in polar coordinates (s, t). The program
asserts the value 0.8292 at the height 1/2 on the axis and compares the axis with the closed form eq:pgn-hemisphere.
For each angle t < pi/2 the function increases with s, so each level curve is found by bisection.
"""

import math

from mhb.figlib import WIDE, figure

L = 700


def legendre(c):
    p = [1.0, c]
    for k in range(2, L + 2):
        p.append(((2 * k - 1) * c * p[-1] - (k - 1) * p[-2]) / k)
    return p


P0 = legendre(0.0)
COEF = [(P0[k - 1] - P0[k + 1]) / 2 if k % 2 else 0.0 for k in range(1, L)]


def value(s, p):
    v, q = 0.5, 1.0
    for k in range(1, L):
        q *= s
        if q < 1e-13:
            break
        v += COEF[k - 1] * q * p[k]
    return v


def axis(h):
    return 0.5 * (1 + (1 - (1 - h * h) / math.sqrt(1 + h * h)) / h)


ONE = legendre(1.0)
for h in (0.2, 0.5, 0.9):
    assert abs(value(h, ONE) - axis(h)) < 1e-9
assert f"{value(0.5, ONE):.4f}" == "0.8292"


def level(c, n=60):
    pts = []
    for i in range(n):
        t = math.pi / 2 * (1 - (1 - i / n) ** 1.5)
        p = legendre(math.cos(t))
        lo, hi = 0.0, 0.985
        if value(hi, p) < c:
            break
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if value(mid, p) < c else (lo, mid)
        pts.append((lo * math.sin(t), lo * math.cos(t)))
    pts.append((1.0, 0.0))
    return [(-x, z) for x, z in reversed(pts)] + pts[1:]


LEVELS = {c: level(c) for c in (0.6, 0.7, 0.8, 0.9)}
assert all(abs(axis(pts[len(pts) // 2][1]) - c) < 1e-6 for c, pts in LEVELS.items())

ALT = ("A circle whose upper half is drawn thick and marked 1 and whose lower half is thin and marked 0. Nine level "
       "curves join the left end and the right end of the equator. The middle one is a straight line with the value "
       "0.5; the others bend toward the poles. A point halfway up the axis is marked 0.8292.")


@figure("n9-pgn-hemisphere", size=(WIDE * 0.75, 2.9), aspect="equal", alt=ALT)
def draw(c):
    up = [(math.cos(math.pi * i / 90), math.sin(math.pi * i / 90)) for i in range(91)]
    c.path([(x, -z) for x, z in up], color="ink", width=0.8)
    c.path(up, color="accent", width=2.0)
    for v, pts in LEVELS.items():
        c.path(pts, color="accent", width=0.8)
        c.path([(x, -z) for x, z in pts], color="accent", width=0.8)
        i = len(pts) // 2
        if v == 0.8:
            i = min(range(len(pts)), key=lambda j: abs(pts[j][0] + 0.3))
        c.label(pts[i], f"{v}", pos="center", size="scriptsize", halo=True)
        i = len(pts) // 2
        c.label((0, -pts[i][1]), f"{1 - v:.1f}", pos="center", size="scriptsize", halo=True)
    c.segment((-1, 0), (1, 0), color="accent", width=0.8)
    c.label((0, 0), "0.5", pos="center", size="scriptsize", halo=True)
    c.point((0, 0.5), color="ink")
    c.label((0, 0.5), "0.8292", pos="right", size="scriptsize", gap=4)
    c.label((math.cos(0.9), math.sin(0.9)), "1", pos="above right", size="footnotesize", gap=4)
    c.label((math.cos(0.9), -math.sin(0.9)), "0", pos="below right", size="footnotesize", gap=4)
