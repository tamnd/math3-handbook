"""A6, Chapter 6, fig:hadj-cyclic. The homomorphisms Z/4 -> Z/6.

Left: two clocks, Z/4 with 4 points and Z/6 with 6 points, and the map x -> 3x drawn as arrows from each x to 3x mod
6. Right: the six candidates y for the image of 1, with 4y mod 6 beside each; only y = 0 and y = 3 have 4y = 0, and
these are marked. The program checks that y gives a well defined map x -> xy exactly when 4y = 0 mod 6, that these y
are 0 and 3 (prop:hadj-cyclic-hom: Hom = Z/gcd(4, 6) = Z/2, the maps x -> c (6/2) x), and the arrows of x -> 3x.
"""

import math
from math import gcd

from mhb.figlib import FULL, figure

M, N = 4, 6


def well_defined(y):
    return all((x * y) % N == ((x + M) * y) % N for x in range(M))


GOOD = [y for y in range(N) if (M * y) % N == 0]
assert GOOD == [y for y in range(N) if well_defined(y)] == [0, 3]
assert len(GOOD) == gcd(M, N) and [c * (N // gcd(M, N)) % N for c in range(gcd(M, N))] == GOOD
IMAGE = {x: (3 * x) % N for x in range(M)}
assert IMAGE == {0: 0, 1: 3, 2: 0, 3: 3}

ALT = ("Two panels. Left: two circles of points, the clock Z mod 4 with points 0 to 3 and the clock Z mod 6 with "
       "points 0 to 5. Arrows in the accent colour send 0 and 2 to 0 and 1 and 3 to 3, the map x to 3x. Right: a "
       "column of the six elements y of Z mod 6, each with the value of 4y mod 6: 0, 4, 2, 0, 4, 2. The rows y "
       "equal to 0 and y equal to 3, where 4y is 0, are shaded in the accent colour.")


def clock(c, centre, n, r, inner=()):
    pts = {}
    c.circle(centre, r, color="light", width=0.5)
    for k in range(n):
        t = math.pi / 2 - 2 * math.pi * k / n
        p = (centre[0] + r * math.cos(t), centre[1] + r * math.sin(t))
        pts[k] = p
        c.point(p, r=2.0)
        s = r - 0.2 if k in inner else r + 0.22     # inside the circle where the arrows pass outside
        c.label((centre[0] + s * math.cos(t), centre[1] + s * math.sin(t)), str(k), pos="center", gap=0,
                size="scriptsize")
    return pts


@figure("a6-hadj-cyclic", size=(FULL, 2.0), panels=2, alt=ALT)
def cyclic(a, b):
    left = clock(a, (0.0, 0.0), M, 0.7, inner=(1,))
    right = clock(a, (2.6, 0.0), N, 0.7, inner=(4, 5))
    for x, y in IMAGE.items():
        p, q = left[x], right[y]
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        a.arrow((p[0] + 0.08 * u[0], p[1] + 0.08 * u[1]), (q[0] - 0.1 * u[0], q[1] - 0.1 * u[1]), color="accent",
                width=0.6)
    a.label((0.0, -1.15), r"\mathbb{Z}/4", pos="center", size="footnotesize")
    a.label((2.6, -1.15), r"\mathbb{Z}/6", pos="center", size="footnotesize")
    a.label((1.3, 1.15), r"x \mapsto 3x", pos="center", size="footnotesize", color="accent")

    h = 0.3
    b.label((0.0, 0.5 * h), "y", pos="center", size="footnotesize")
    b.label((1.0, 0.5 * h), r"4y \bmod 6", pos="center", size="footnotesize")
    for y in range(N):
        y0 = -(y + 1) * h
        box = [(-0.4, y0), (1.6, y0), (1.6, y0 + h), (-0.4, y0 + h)]
        if y in GOOD:
            b.region(box, color="accent")
        b.path(box, closed=True, color="muted", width=0.4)
        b.label((0.0, y0 + h / 2), str(y), pos="center", gap=0, size="scriptsize")
        b.label((1.0, y0 + h / 2), str((M * y) % N), pos="center", gap=0, size="scriptsize")
    b.label((1.8, -2.5 * h), r"y = 0,\ 3:\ x \mapsto xy", pos="right", size="scriptsize", color="accent")
    b.label((1.8, -4.5 * h), r"\operatorname{Hom} \cong \mathbb{Z}/2", pos="right", size="scriptsize")
