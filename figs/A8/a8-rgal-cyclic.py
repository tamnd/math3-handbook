"""A8, Chapter 1, fig:rgal-cyclic. The six representations of C_6 of degree 1 over the complex numbers.

The representation with index m sends the generator to zeta^m, where zeta = exp(2 pi i / 6). The program places the
points zeta^{mj} for j = 0, ..., 5 on the unit circle and joins them in the order of j. It checks that the six points
are distinct exactly for m = 1 and m = 5, the faithful ones, that m = 0 puts all six points at 1, and that the
number of distinct points is the order of zeta^m, which is 6 / gcd(m, 6).
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 6
ZETA = cmath.exp(2j * math.pi / N)


def orbit(m):
    return [ZETA ** (m * j) for j in range(N)]


def distinct(zs):
    out = []
    for z in zs:
        if all(abs(z - w) > 1e-9 for w in out):
            out.append(z)
    return out


for m in range(N):
    assert len(distinct(orbit(m))) == N // math.gcd(m, N)
assert [m for m in range(N) if len(distinct(orbit(m))) == N] == [1, 5]
assert all(abs(z - 1) < 1e-9 for z in orbit(0))

ALT = ("Six unit circles for m equal 0 to 5. Each shows the points zeta to the power m j for j from 0 to 5 joined in "
       "order. For m equal 0 there is one point at 1. For m equal 3 the path goes back and forth between 1 and minus 1. "
       "For m equal 2 and 4 it runs twice around a triangle. For m equal 1 and 5, drawn in color, it is a hexagon "
       "run forward or back, with an arrow from 1 to the next point.")


@figure("a8-rgal-cyclic", size=(FULL, 1.25), alt=ALT)
def cyclic(c):
    rad = 0.85
    for m in range(N):
        x0 = 2.3 * m
        c.circle((x0, 0), rad, color="light", width=0.5)
        col = "accent" if m in (1, 5) else "ink"
        pts = [(x0 + rad * z.real, rad * z.imag) for z in orbit(m)]
        if m:
            c.path(pts, color=col, width=0.8 if m in (1, 5) else 0.6, closed=True)
        for p in pts:
            c.point(p, color=col, r=1.5)
        if m in (1, 5):
            c.arrow(pts[0], (0.45 * pts[0][0] + 0.55 * pts[1][0], 0.45 * pts[0][1] + 0.55 * pts[1][1]), color=col,
                    width=1.1)
        c.label((x0, -rad - 0.35), f"m = {m}", pos="center", size="footnotesize")
