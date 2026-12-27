"""A15, Chapter 3, fig:schz-coprime. A map of order 7 and a map of order 3 on the corners of the cube (Z/2)^3."""

from itertools import product

from mhb.figlib import FULL, figure

V = list(product((0, 1), repeat=3))


def alpha(v):       # the matrix with the rows 001, 101, 010
    x, y, z = v
    return (z, (x + z) % 2, y)


def beta(v):
    x, y, z = v
    return (z, x, y)


ORBIT = [(1, 0, 0)]
while alpha(ORBIT[-1]) != ORBIT[0]:
    ORBIT.append(alpha(ORBIT[-1]))
assert len(ORBIT) == 7 and ORBIT[:4] == [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)]
COMM = {tuple((a + b) % 2 for a, b in zip(v, beta(v))) for v in V}
FIXED = {v for v in V if beta(v) == v}
assert COMM == {v for v in V if sum(v) % 2 == 0} and FIXED == {(0, 0, 0), (1, 1, 1)}
ALT = ("Two cubes whose corners are the vectors from 000 to 111. Left: seven arrows form a cycle through the corners 100, 010, 001, 110, "
       "011, 111 and 101, and 000 is a separate dot. Right: the corners 000, 110, 101 and 011 are filled. Square frames stand around 000 and "
       "111. Three arrows form a cycle from 110 to 011 to 101, and three others one from 100 to 010 to 001.")


def at(x0, v):
    x, y, z = v
    return (x0 + 2.0 * x - y + 1.37 * z, 1.13 * y + 2.57 * z)


@figure("a15-schz-coprime", size=(FULL, 2.6), alt=ALT)
def coprime(c):
    side = {(0, 0, 0): (0.06, -0.4), (1, 0, 0): (0.13, -0.36), (0, 1, 0): (-0.28, -0.31), (0, 0, 1): (0.13, 0.36), (1, 1, 0): (-0.15, -0.36),
            (0, 1, 1): (-0.1, 0.36), (1, 0, 1): (0.36, 0.22), (1, 1, 1): (0, 0.4)}
    for x0 in (0, 6.4):
        for v in V:
            for i in range(3):
                if v[i] == 0:
                    w = tuple(1 if j == i else a for j, a in enumerate(v))
                    c.segment(at(x0, v), at(x0, w), color="muted", width=0.5)

    def move(x0, v, w):
        (a, b), (p, q) = at(x0, v), at(x0, w)
        n = ((p - a) ** 2 + (q - b) ** 2) ** 0.5
        s = 0.15 / n
        c.arrow((a + s * (p - a), b + s * (q - b)), (p - s * (p - a), q - s * (q - b)), color="accent", width=1.3)

    for v in ORBIT:
        move(0, v, alpha(v))
    for v in V:
        if v not in FIXED:
            move(6.4, v, beta(v))
    for v in V:
        c.point(at(0, v), r=2.4)
        x, y = at(6.4, v)
        if v in FIXED:
            c.rounded_rect(x - 0.19, y - 0.19, x + 0.19, y + 0.19, 0.03, color="ink", width=1.1, fill="white")
        c.point((x, y), r=2.8, hollow=v not in COMM)
        for a, b in (at(0, v), (x, y)):
            c.label((a + side[v][0], b + side[v][1]), "".join(map(str, v)), pos="center", size="scriptsize")
