"""A20, Chapter 5, fig:afla-opening. The basis elements t^n x of the loop algebra of sl_2, x in e, h, f, drawn at
the point (n, k), where n is the power of t and k is the weight of x under ad h divided by 2. The program builds the
2 x 2 matrices of e, f, h, computes the four brackets [e, f], [t f, t^{-1} e], [h, t f] and [h, t^{-1} e] with the
bracket t^m x, t^n y -> t^(m+n)[x, y], and checks: [e, f] = h, [t f, t^{-1} e] = -h, ad h has the weights 2, -2 on
e, f, so t f sits at (1, -1) and t^{-1} e at (-1, 1). The four generators e, f, t f, t^{-1} e are filled; the other
points are hollow."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

E = ((0, 1), (0, 0))
F = ((0, 0), (1, 0))
H = ((1, 0), (0, -1))


def mul(x, y):
    return tuple(tuple(sum(Fraction(x[i][k]) * y[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def br(x, y):
    p, q = mul(x, y), mul(y, x)
    return tuple(tuple(p[i][j] - q[i][j] for j in range(2)) for i in range(2))


def lbr(a, b):
    """The bracket of the loop algebra on (power, matrix) pairs."""
    return (a[0] + b[0], br(a[1], b[1]))


def scale(c, x):
    return tuple(tuple(c * v for v in row) for row in x)


assert lbr((0, E), (0, F)) == (0, H)
assert lbr((1, F), (-1, E)) == (0, scale(-1, H))
assert br(H, E) == scale(2, E) and br(H, F) == scale(-2, F)
WEIGHT = {"e": 1, "h": 0, "f": -1}
GENS = {(0, 1): "e", (0, -1): "f", (1, -1): "t f", (-1, 1): "t^{-1} e"}
assert all(WEIGHT[name[-1]] == k for (n, k), name in GENS.items())

ALT = ("A grid of dots with the horizontal coordinate n from -3 to 3, the power of t, and the vertical coordinate "
       "k from -1 to 1: the top row is t^n e, the middle row t^n h, the bottom row t^n f. Four dots are filled and "
       "joined to the origin by arrows: e at (0, 1), f at (0, -1), t f at (1, -1) and t^{-1} e at (-1, 1). The "
       "other dots are hollow.")


@figure("a20-afla-opening", size=(FULL, 2.5), aspect="equal", alt=ALT)
def draw(c):
    c.view(-4.4, 3.9, -2.15, 1.6)
    for n in range(-3, 4):
        c.label((n, -1.9), str(n), pos="center", size="scriptsize")
    c.label((-3.3, -1.9), "n =", pos="left", size="scriptsize")
    for n in range(-3, 4):
        for k in (-1, 0, 1):
            if (n, k) in GENS:
                continue
            c.point((n, k), r=1.8, hollow=True)
    for (n, k), name in GENS.items():
        c.arrow((0, 0), (0.88 * n, 0.88 * k), color="accent")
        c.point((n, k), r=2.4)
        side = "above" if k > 0 else "below"
        c.label((n, k), name, pos=side, size="scriptsize")
    c.label((-3.4, 1), r"t^n e", pos="left", size="scriptsize")
    c.label((-3.4, 0), r"t^n h", pos="left", size="scriptsize")
    c.label((-3.4, -1), r"t^n f", pos="left", size="scriptsize")
