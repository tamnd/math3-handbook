"""N7, Chapter 6, fig:refl-holder-equality. The vector f = (2, 1) of the plane with ||.||_3 and its norming vector.

||f||_3 = 9^{1/3}, and u_f = |f|^2 sgn f/||f||_3^2 = 9^{-2/3} (4, 1). The program checks that ||u_f||_{3/2} = 1, that
<u_f, f/||f||_3> = 1, and that <u_f, x> <= 1 on many points x of the unit sphere of ||.||_3, so the line <u_f, x> = 1
touches the ball at f/||f||_3.
"""

import math

from mhb.figlib import FULL, figure

N = 720
CIRCLE = [(math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)) for i in range(N)]


def norm(p, v):
    return (abs(v[0]) ** p + abs(v[1]) ** p) ** (1 / p)


def sphere(p):
    return [(x / norm(p, (x, y)), y / norm(p, (x, y))) for x, y in CIRCLE]


F = (2, 1)
NF = norm(3, F)
X0 = (F[0] / NF, F[1] / NF)
U = (4 * 9 ** (-2 / 3), 9 ** (-2 / 3))
assert abs(NF - 9 ** (1 / 3)) < 1e-12
assert abs(norm(1.5, U) - 1) < 1e-12
assert abs(U[0] * X0[0] + U[1] * X0[1] - 1) < 1e-12
assert max(U[0] * x + U[1] * y for x, y in sphere(3)) <= 1 + 1e-12

ALT = ("Two panels, each with a unit ball in the plane. Left: the rounded square of the norm with index 3, a "
       "point on its boundary in the direction of (2, 1), and a line that touches the ball at this point and "
       "leaves the ball on one side. Right: the unit ball of the norm with index 3/2, which is between a diamond "
       "and a disc, with the point u_f, near (1, 0.25), on its boundary.")


def axes(c):
    c.view(-1.3, 1.9, -1.25, 1.25)
    c.path([(-1.4, 0), (1.7, 0)], color="muted", width=0.4)
    c.path([(0, -1.3), (0, 1.4)], color="muted", width=0.4)


@figure("n7-refl-holder-equality", size=(FULL, 2.1), panels=2, share=True, aspect="equal", alt=ALT)
def holder(left, right):
    axes(left)
    left.region(sphere(3), color="series1", k=0.82, edge="series1", width=0.9)
    d = (1 / math.sqrt(17), -4 / math.sqrt(17))  # the direction of the line, orthogonal to (4, 1)
    a, b = (X0[0] - 0.6 * d[0], X0[1] - 0.6 * d[1]), (X0[0] + 0.6 * d[0], X0[1] + 0.6 * d[1])
    left.segment(a, b, color="series2", width=0.9)
    left.point(X0, r=1.5)
    left.label(X0, r"f / \lVert f \rVert_3", pos="below right", size="scriptsize", gap=3)
    left.label(a, r"\varphi_{u_f} = 1", pos="right", size="scriptsize")
    left.caption = r"$\lVert \cdot \rVert_3$"
    axes(right)
    right.region(sphere(1.5), color="series1", k=0.82, edge="series1", width=0.9)
    right.point(U, r=1.5)
    right.label(U, "u_f", pos="above right", size="scriptsize", gap=3)
    right.caption = r"$\lVert \cdot \rVert_{3/2}$"
