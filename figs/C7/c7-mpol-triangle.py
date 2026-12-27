"""C7, Chapter 6, fig:mpol-triangle. The matching polytope of a triangle: a fifth corner and the plane that cuts it off.

The program finds the corners of x >= 0, x_i + x_j <= 1 by trying all triples of constraints, and checks that the plane
x_1 + x_2 + x_3 = 1 separates (1/2, 1/2, 1/2) from the other four."""

from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import FULL, figure, tint

ROWS = [((-1, 0, 0), 0), ((0, -1, 0), 0), ((0, 0, -1), 0), ((1, 1, 0), 1), ((1, 0, 1), 1), ((0, 1, 1), 1)]


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


CORNERS = set()
for t in combinations(ROWS, 3):
    m, r = [k[0] for k in t], [k[1] for k in t]
    if d := det(m):
        x = tuple(Q(det([[r[i] if j == k else m[i][j] for j in range(3)] for i in range(3)]), d) for k in range(3))
        if all(sum(a * b for a, b in zip(row, x)) <= s for row, s in ROWS):
            CORNERS.add(x)
O, E1, E2, E3, H = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (Q(1, 2),) * 3
assert CORNERS == {O, E1, E2, E3, H} and [sum(x) for x in (O, E1, E2, E3, H)] == [0, 1, 1, 1, Q(3, 2)]

ALT = ("Two polytopes in space on three coordinate axes. Left: a body with the corners 0, the three unit points and one more corner, a "
       "filled square, in front of the triangle of the unit points. Three edges lead from the square to the unit points. The label is "
       "(1/2, 1/2, 1/2). Right: a tetrahedron with the corner 0 and the three unit points. Its front face is shaded.")


def flat(p):
    x, y, z = (float(t) for t in p)
    return (-0.62 * x + 1.0 * y, -0.52 * x - 0.12 * y + 1.0 * z)


@figure("c7-mpol-triangle", size=(FULL, 2.1), panels=2, alt=ALT)
def triangle(a, b):
    for c in (a, b):
        c.view(-1.05, 1.6, -0.85, 1.42)
        c.polygon([flat(p) for p in (E1, E2, E3)], fill=tint("accent", 0.93 if c is a else 0.72), color="ink", width=1.2)
        for p, name, side in ((E1, "x_1", "left"), (E2, "x_2", "right"), (E3, "x_3", "above")):
            c.segment(flat(O), flat(p), color="muted", width=0.8, dash="dashed")
            q = flat(tuple(1.28 * t for t in p))
            c.segment(flat(p), q, color="muted", width=0.7)
            c.label(q, name, pos=side, size="footnotesize")
            c.point(flat(p), r=2.0)
        c.point(flat(O), r=2.0)
    for p in (E1, E2, E3):
        a.segment(flat(H), flat(p), color="accent", width=1.2)
    x, y = flat(H)
    h = 0.045
    a.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="accent", color="accent", width=0.4)
    a.label((0.72, 0.85), r"(\frac12, \frac12, \frac12)", pos="right", color="accent", size="footnotesize")
    a.segment((0.74, 0.8), (x + 0.07, y + 0.08), color="accent", width=0.5)
