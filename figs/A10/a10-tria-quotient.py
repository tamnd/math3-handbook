"""A10, Chapter 11, fig:tria-quotient. A triangulated category and its quotient by a triangulated subcategory.

The program checks the picture in the category of finite-dimensional graded spaces over a product of two fields. An
object is a pair of Euler numbers there, N has the first number 0, and the quotient keeps the first number.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

X1, X, N = (2, 1), (2, 4), (0, 3)                                  # X' -> X -> N is the triangle of s
assert tuple(p + q for p, q in zip(X1, N)) == X and N[0] == 0 and X1[0] == X[0] and X1 != X

ALT = ("On the left a large oval, the category T, with a smaller shaded oval N inside it. Outside N are two points X' "
       "and X with an arrow s from X' to X, and an arrow goes from X to a point N in the small oval. An arrow Q leads "
       "to the right oval, the quotient. There the shaded oval has become one point 0, and an arrow with the sign of "
       "an isomorphism joins X' and X.")


def oval(x, y, a, b, n=80):
    return [(x + a * cos(2 * pi * i / n), y + b * sin(2 * pi * i / n)) for i in range(n)]


@figure("a10-tria-quotient", size=(0.9 * FULL, 2.3), alt=ALT)
def quotient(c):
    for x, name in ((0, r"\mathcal{T}"), (7.6, r"\mathcal{T}/\mathcal{N}")):
        c.path(oval(x, 0, 2.6, 1.65), color="muted", closed=True, width=0.9)
        c.label((x - 2.1, 1.3), name, pos="above left")
    c.region(oval(1.35, 0, 0.8, 1.05), color="accent", k=0.82, edge="accent", width=0.8)
    c.label((1.35, 0.95), r"\mathcal{N}", pos="below", color="accent", size="small")
    x1, x, n = (-1.45, 0.75), (-0.75, -0.75), (1.35, -0.3)
    c.arrow((x1[0] + 0.05, x1[1] - 0.12), (x[0] - 0.06, x[1] + 0.13), color="accent", width=1.1)
    c.label(((x1[0] + x[0]) / 2, 0), "s", pos="left", color="accent")
    c.arrow((x[0] + 0.14, x[1] + 0.03), (n[0] - 0.14, n[1] - 0.03), width=0.9)
    c.point(x1, "X'", pos="above", r=2)
    c.point(x, "X", pos="below", r=2)
    c.point(n, "N", pos="right", r=2)
    c.arrow((3.05, 0), (4.55, 0), label="Q", at=0.5, pos="above", width=1.0)
    s = 7.6
    c.arrow((s + x1[0] + 0.05, x1[1] - 0.12), (s + x[0] - 0.06, x[1] + 0.13), color="accent", width=1.1)
    c.label((s + (x1[0] + x[0]) / 2, 0), r"\cong", pos="left", color="accent")
    c.point((s + x1[0], x1[1]), "X'", pos="above", r=2)
    c.point((s + x[0], x[1]), "X", pos="below", r=2)
    c.point((s + 1.35, 0), "0", pos="right", color="accent", r=2.6)
