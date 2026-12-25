"""T8, Chapter 9, fig:dsub-height. The plane 3x - 5y + 2z = 0, its integer points, a cell and a larger parallelogram.

The program checks that (1, 1, 1) and (5, 3, 0) are a basis of the integer points of the plane, with the cross product
-(3, -5, 2) of length sqrt(38), and that (5, 3, 0) and (2, 0, -3) give three times this area.
"""

from math import sqrt

from mhb.figlib import figure

N = (3, -5, 2)
B1, B2, W = (1, 1, 1), (5, 3, 0), (2, 0, -3)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def mul(s, v):
    return tuple(s * c for c in v)


assert cross(B1, B2) == (-3, 5, -2) and cross(B2, W) == (-9, 15, -6)
assert all(sum(n * c for n, c in zip(N, v)) == 0 for v in (B1, B2, W))
AREA = sqrt(sum(c * c for c in cross(B1, B2)))
assert abs(AREA - sqrt(38)) < 1e-12 and int(AREA * 1000) == 6164
assert abs(sqrt(sum(c * c for c in cross(B2, W))) - 3 * AREA) < 1e-12
# Every integer point of the plane is a B1 + b B2: x = a + 5b, y = a + 3b, so b = (x - y)/2 and z = a must work out.
for x in range(-6, 7):
    for y in range(-6, 7):
        if (5 * y - 3 * x) % 2 == 0:
            z = (5 * y - 3 * x) // 2
            b2 = x - y
            assert b2 % 2 == 0 and add(mul(z, B1), mul(b2 // 2, B2)) == (x, y, z)

S = 1.25
CORNERS = [add(mul(s, B2), mul(t, W)) for s, t in ((-S, -S), (S, -S), (S, S), (-S, S))]
PTS = []
for a in range(-12, 13):
    for b in range(-6, 7):
        p = add(mul(a, B1), mul(b, B2))
        # the coordinates of p in the basis B2, W: p = s B2 + t W with t = -z/3 and s = (x - 2t)/5
        t = -p[2] / 3
        s = (p[0] - 2 * t) / 5
        if abs(s) <= S + 1e-9 and abs(t) <= S + 1e-9:
            PTS.append(p)
assert (0, 0, 0) in PTS and B1 in PTS and B2 in PTS and W in PTS and len(PTS) > 15

ALT = ("A tilted plane patch in space with a lattice of dots, its integer points. Near the origin a small shaded "
       "parallelogram with the corners 0, (1, 1, 1), (6, 4, 1) and (5, 3, 0) is one cell. A larger dashed parallelogram "
       "with the corners 0, (5, 3, 0), (7, 3, -3) and (2, 0, -3) holds three cells in area. An arrow from the origin "
       "shows the normal (3, -5, 2).")


@figure("t8-dsub-height", size=(4.2, 3.2), view=(0, 25), alt=ALT)
def plot(c):
    c.polygon3(CORNERS, fill="muted", k=0.88, opacity=0.6)
    c.polygon3([(0, 0, 0), B1, add(B1, B2), B2], fill="accent", k=0.55, opacity=0.85, edge="accent")
    big = [(0, 0, 0), B2, add(B2, W), W]
    for i in range(4):
        c.segment3(big[i], big[(i + 1) % 4], color="accent", width=0.8, dash="dashed")
    for p in PTS:
        c.point(p, r=1.2)
    c.arrow3((0, 0, 0), N, color="ink", width=0.9, label="(3, -5, 2)", pos="left", halo=True)
    c.label(B1, "(1, 1, 1)", pos="above", size="footnotesize", halo=True)
    c.label(B2, "(5, 3, 0)", pos="right", size="footnotesize", halo=True)
    c.label(W, "(2, 0, -3)", pos="left", size="footnotesize", halo=True)
