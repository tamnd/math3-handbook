"""A10, Chapter 8, fig:spsq-extension. The groups Z/4 and Z/2 + Z/2 with a subgroup of order two and the same layers."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def order(g, add, zero):
    n, x = 1, g
    while x != zero:
        n, x = n + 1, add(x, g)
    return n


assert order(1, lambda a, b: (a + b) % 4, 0) == 4
assert order((1, 0), lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2), (0, 0)) == 2

ALT = ("Left: the elements 0, 1, 2 and 3 of the group Z mod 4 on a circle. The dots 0 and 2 are filled, 1 and 3 are "
       "hollow. Four colored arrows lead from 0 to 1, 2, 3 and back to 0. Right: the four elements of the sum of two "
       "copies of Z mod 2 at the corners of a square. The dots (0, 0) and (0, 1) are filled, (1, 0) and (1, 1) are "
       "hollow. Two colored arrows lead from (0, 0) to (1, 0) and back.")


@figure("a10-spsq-extension", size=(FULL, 2.4), alt=ALT)
def extension(c):
    R = 1.35

    def at(t):
        return R * cos(t), R * sin(t)

    for n in range(4):
        t0, t1 = pi / 2 - n * pi / 2 - 0.13, pi / 2 - (n + 1) * pi / 2 + 0.13
        c.path([at(t0 + (t1 - t0) * s / 24) for s in range(25)], color="accent", width=1.0, arrow="->")
        c.point(at(pi / 2 - n * pi / 2), str(n), pos=90 - 90 * n, r=2.8, hollow=n % 2 == 1)
    c.label((0, -2.25), r"\mathbb{Z}/4", pos="center")
    ox, h = 5.2, 1.1
    P = {(a, b): (ox + 2.6 * a, -h + 2 * h * b) for a in range(2) for b in range(2)}
    (x0, y0), (x1, y1) = P[(0, 0)], P[(1, 0)]
    for s0, s1, sg in ((x0, x1, 1), (x1, x0, -1)):
        pts = []
        for s in range(25):
            u = 0.06 + 0.88 * s / 24
            pts.append((s0 + (s1 - s0) * u, y0 + sg * 1.1 * u * (1 - u)))
        c.path(pts, color="accent", width=1.0, arrow="->")
    for (a, b), p in P.items():
        c.point(p, f"({a}, {b})", pos="left" if a == 0 else "right", r=2.8, hollow=a == 1)
    c.label((ox + 1.3, -2.25), r"\mathbb{Z}/2 \oplus \mathbb{Z}/2", pos="center")
