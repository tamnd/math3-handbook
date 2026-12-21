"""C3, Chapter 3, fig:luc-hager. Hager's method on B = [[1, 2], [-3, 1]] in the plane.

The function f(x) = ||B x||_1 is a norm, so its level set f = t is the parallelogram with the vertices
+-t B^{-1} e_1 and +-t B^{-1} e_2. The program runs alg:luc-hager from x = (1/2, 1/2) in exact rational
arithmetic and checks the numbers of sec:luc-estimate: y = (3/2, -1), gamma = 5/2, xi = (1, -1), z = (4, 1), the
move to e_1, then gamma = 4 = ||B||_1 and the stop. It also checks f(+-e_2) = 3."""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

B = [[Fr(1), Fr(2)], [Fr(-3), Fr(1)]]


def mv(M, x):
    return [M[0][0] * x[0] + M[0][1] * x[1], M[1][0] * x[0] + M[1][1] * x[1]]


def f(x):
    return sum(abs(v) for v in mv(B, x))


def hager(x):
    """The iterates of alg:luc-hager with their estimates."""
    path = []
    while True:
        y = mv(B, x)
        g = sum(abs(v) for v in y)
        xi = [1 if v >= 0 else -1 for v in y]
        z = mv([[B[0][0], B[1][0]], [B[0][1], B[1][1]]], xi)
        path.append((x, y, g, xi, z))
        j = max(range(2), key=lambda i: abs(z[i]))
        if abs(z[j]) <= z[0] * x[0] + z[1] * x[1]:
            return path
        x = [Fr(int(i == j)) for i in range(2)]


PATH = hager([Fr(1, 2), Fr(1, 2)])
assert PATH[0][1:] == ([Fr(3, 2), -1], Fr(5, 2), [1, -1], [4, 1])
assert len(PATH) == 2 and PATH[1][0] == [1, 0] and PATH[1][2] == 4
assert max(abs(B[0][j]) + abs(B[1][j]) for j in range(2)) == 4
assert f([0, 1]) == f([0, -1]) == 3
BINV = [[Fr(1, 7), Fr(-2, 7)], [Fr(3, 7), Fr(1, 7)]]
V = [mv(BINV, e) for e in ([1, 0], [0, 1])]
assert all(f(v) == 1 for v in V)

ALT = ("The square with corners (1, 0), (0, 1), (-1, 0) and (0, -1), the unit ball of the 1-norm, drawn in ink. "
       "Three nested grey parallelograms are the level lines f = 1, 2 and 3. An accent circle at (1/2, 1/2) on the "
       "edge of the square, where f = 5/2, has an arrow to the corner (1, 0), an accent dot where f = 4. The "
       "corners (0, 1) and (0, -1) lie on the level line f = 3.")


@figure("c3-luc-hager", size=(WIDE * 0.8, 2.6), alt=ALT)
def hager_fig(c):
    c.axes(-1.45, 1.45, -1.45, 1.45, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], zero="",
           yticklabels=["", ""], over=0.12, halo=["x-1"])
    for t in (1, 2, 3):
        a, b = [float(t * v) for v in V[0]], [float(t * v) for v in V[1]]
        c.path([(a[0], a[1]), (b[0], b[1]), (-a[0], -a[1]), (-b[0], -b[1])], color="muted", width=0.5,
               closed=True)
        c.label((-a[0], -a[1]), f"f = {t}", pos="below", size="scriptsize", color="muted", gap=2, halo=True)
    c.path([(1, 0), (0, 1), (-1, 0), (0, -1)], color="ink", width=1.0, closed=True)
    c.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6, halo=True)
    c.label((0, -1), "-1", pos="below left", size="footnotesize", gap=2.6, halo=True)
    c.arrow((0.5, 0.5), (0.95, 0.05), color="accent", width=0.8)
    c.point((0.5, 0.5), r=2.4, color="accent", hollow=True)
    c.label((0.5, 0.5), r"f = \tfrac52", pos="above right", size="footnotesize", gap=9)
    c.point((1, 0), r=2.0, color="accent")
    c.label((1, 0), "f = 4", pos="above right", size="footnotesize", gap=3)
