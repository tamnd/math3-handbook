"""T8, Chapter 7, fig:dsie-kernel. The integer solutions of x + 2y + 3z = 0 in their plane, without distortion.

The program writes the lattice in an orthonormal basis of the plane, so lengths and angles are true. It checks that
the drawn points are integer solutions and that the cell has the area sqrt(14).
"""

from math import isclose, sqrt

from mhb.figlib import figure

B1, B2 = (1, 1, -1), (2, -1, 0)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


assert dot(B1, (1, 2, 3)) == 0 and dot(B2, (1, 2, 3)) == 0
E1 = [t / sqrt(5) for t in B2]
W = [a - dot(B1, E1) * b for a, b in zip(B1, E1)]
E2 = [t / sqrt(dot(W, W)) for t in W]


def flat(v):
    return (dot(v, E1), dot(v, E2))


P1, P2 = flat(B1), flat(B2)
assert isclose(abs(P1[0] * P2[1] - P1[1] * P2[0]), sqrt(14))
assert isclose(dot(B1, B1) * dot(B2, B2) - dot(B1, B2) ** 2, 14)
PTS = []
for i in range(-4, 5):
    for j in range(-4, 5):
        v = tuple(i * a + j * b for a, b in zip(B1, B2))
        x, y = flat(v)
        if -4.6 <= x <= 4.6 and -3.4 <= y <= 3.4:
            assert dot(v, (1, 2, 3)) == 0
            PTS.append((x, y))

ALT = ("A lattice of points in a plane, drawn true to scale. From the origin two arrows go to (1, 1, -1) and to "
       "(2, -1, 0). The parallelogram that they span is shaded. It has the area sqrt(14).")


@figure("t8-dsie-kernel", size=(4.0, 2.9), aspect="equal", alt=ALT)
def plot(c):
    c.view(-4.9, 4.9, -3.6, 3.6)
    cell = [(0, 0), P2, (P1[0] + P2[0], P1[1] + P2[1]), P1]
    c.region(cell, color="series3", edge="series3", width=0.5)
    for p in PTS:
        c.point(p, color="ink", r=1.5)
    c.arrow((0, 0), P1, color="series1", width=1.0)
    c.arrow((0, 0), P2, color="series2", width=1.0)
    c.label(P1, "(1, 1, -1)", pos="above left", color="series1", size="footnotesize")
    c.label(P2, "(2, -1, 0)", pos="below right", color="series2", size="footnotesize")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
