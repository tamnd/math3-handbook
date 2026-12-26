"""C7, Chapter 2, fig:pldy-opening. The triangle graph, the polytope of its edge rows, and the repaired polytope.

The program finds the corners of both polytopes in exact arithmetic: it solves each set of three rows and keeps the
feasible solutions. It checks that x >= 0, x_i + x_j <= 1 has the five corners 0, e_1, e_2, e_3 and (1/2, 1/2, 1/2),
and that the row x_1 + x_2 + x_3 <= 1 leaves exactly the four integer ones."""

from fractions import Fraction as F
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

NEG = [((-1, 0, 0), 0), ((0, -1, 0), 0), ((0, 0, -1), 0)]
EDGE = [((1, 1, 0), 1), ((1, 0, 1), 1), ((0, 1, 1), 1)]
CUT = [((1, 1, 1), 1)]


def dot(a, x):
    return sum(p * q for p, q in zip(a, x))


def det(m):
    s = 0
    for p in permutations(range(3)):
        sign = 1
        for i, j in combinations(range(3), 2):
            if p[i] > p[j]:
                sign = -sign
        s += sign * m[0][p[0]] * m[1][p[1]] * m[2][p[2]]
    return s


def corners(rows):
    out = set()
    for three in combinations(rows, 3):
        a = [r[0] for r in three]
        d = det(a)
        if d == 0:
            continue
        x = tuple(F(det([[three[i][1] if j == k else a[i][j] for j in range(3)] for i in range(3)]), d)
                  for k in range(3))
        if all(dot(r, x) <= b for r, b in rows):
            out.add(x)
    return out


O, E1, E2, E3 = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
H = (F(1, 2),) * 3
assert corners(NEG + EDGE) == {O, E1, E2, E3, H}
assert corners(NEG + EDGE + CUT) == {O, E1, E2, E3}
assert all(dot(r, H) == b for r, b in EDGE)
# each edge row is tight at two unit vectors and at H
assert all(sum(dot(r, v) == b for v in (O, E1, E2, E3, H)) == 3 for r, b in EDGE)
VIEW = (125, 15)

ALT = ("Three panels. (a) A graph with three vertices 1, 2, 3 and all three edges. (b) A polytope in space with the "
       "corners 0 and the three unit vectors, and a marked fifth corner with all coordinates one half that sticks "
       "out to the left. (c) The tetrahedron with the corners 0 and the three unit vectors.")


def solid(c, sides, seen, hidden):
    for f, k in sides:
        c.polygon3(f, k=k, opacity=0.7, edge=None)
    for p, q in hidden:
        c.segment3(p, q, color="muted", width=0.7, dash="dotted")
    for p, q in seen:
        c.segment3(p, q, color="ink", width=1.0)
    for v, n, p in ((O, "0", "right"), (E1, "e_1", "left"), (E2, "e_2", "below"), (E3, "e_3", "above")):
        c.point(v, color="ink", label=n, pos=p)


@figure("c7-pldy-opening", size=(FULL, 2.0), panels=3, view=VIEW, alt=ALT)
def opening(a, b, c):
    p = [(0, 0), (1.2, 0), (0.6, 1.04)]
    for i, j in combinations(range(3), 2):
        a.segment(p[i], p[j], color="ink", width=1.0)
    for i, pos in enumerate(("below", "below", "above")):
        a.point(p[i], color="ink", label=str(i + 1), pos=pos)
    a.caption = "a triangle graph"
    h = tuple(float(t) for t in H)
    solid(b, [([O, E2, E3], 0.88), ([E1, E2, h], 0.7), ([E2, E3, h], 0.78)],
          [(O, E2), (O, E3), (E1, E2), (E2, E3), (E1, h), (E2, h), (E3, h)], [(O, E1), (E1, E3)])
    b.point(h, color="accent", r=2.6)
    b.caption = r"$x_i + x_j \le 1$"
    solid(c, [([O, E2, E3], 0.88), ([E1, E2, E3], 0.78)],
          [(O, E2), (O, E3), (E1, E2), (E2, E3), (E1, E3)], [(O, E1)])
    c.caption = r"$x_1 + x_2 + x_3 \le 1$"
