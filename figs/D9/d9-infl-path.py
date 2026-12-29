"""D9, Chapter 2, fig:infl-path. The square {-1,1}^2 with the function AND_2, which is -1 only at (-1,-1), and the
path of two steps from x = (1,1) to y = (-1,-1) in the second proof of the inequality of Poincare for Boolean f.

The program builds the path z^0 = x, z^1 = (y_1, x_2), z^2 = y, finds the step where the value changes (the second
step), and checks Pr[f(x) != f(y)] = 3/8, the bound 1/4 + 1/4 = 1/2 from the two steps, and Var f = 3/4 <= I[f] = 1.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style

PTS = list(product([1, -1], repeat=2))


def f(x):
    return -1 if x == (-1, -1) else 1


X, Y = (1, 1), (-1, -1)
Z = [X, (Y[0], X[1]), Y]
CHANGE = [k for k in range(2) if f(Z[k]) != f(Z[k + 1])]
assert CHANGE == [1]
DIFF = Fraction(sum(1 for a in PTS for b in PTS if f(a) != f(b)), 16)


def z(a, b, i):
    """The point that takes its first i coordinates from b and the others from a."""
    return tuple(b[j] if j < i else a[j] for j in range(2))


STEP = [Fraction(sum(1 for a in PTS for b in PTS if f(z(a, b, i)) != f(z(a, b, i + 1))), 16) for i in range(2)]
assert DIFF == Fraction(3, 8) and STEP == [Fraction(1, 4), Fraction(1, 4)] and DIFF <= sum(STEP)
MEAN = Fraction(sum(f(a) for a in PTS), 4)
INF = [Fraction(sum(1 for a in PTS if f(a) != f(tuple(-a[j] if j == i else a[j] for j in range(2)))), 4)
       for i in range(2)]
assert 1 - MEAN ** 2 == Fraction(3, 4) == 2 * DIFF and sum(INF) == 1
EDGES = [(a, (-a[0], a[1])) for a in PTS if a[0] == 1] + [(a, (a[0], -a[1])) for a in PTS if a[1] == 1]
BOUND = [e for e in EDGES if f(e[0]) != f(e[1])]
assert len(EDGES) == 4 and len(BOUND) == 2

ALT = ("A square with four corners. The lower left corner is a filled dot, the other three corners are hollow. "
       "The left and the lower edges, which meet at the filled corner, are thick and grey. Two arrows follow the "
       "path from the upper right corner x to the upper left corner z^(1) and down to the lower left corner y. "
       "The second arrow, along a thick edge, is labelled: the value changes.")


@figure("d9-infl-path", size=(3.0, 2.2), alt=ALT)
def path(c):
    for a, b in EDGES:
        c.segment(a, b, color="muted", width=2.4 if (a, b) in BOUND else style.CTRL)
    sh = 0.12
    c.arrow((Z[0][0] - sh, Z[0][1] + sh), (Z[1][0] + sh, Z[1][1] + sh), color="accent", width=style.VECTOR)
    c.arrow((Z[1][0] - sh, Z[1][1] - sh), (Z[2][0] - sh, Z[2][1] + sh), color="accent", width=style.VECTOR)
    c.text((-1 - sh, 0.0), "the value changes", pos="left", color="accent")
    for a in PTS:
        c.point(a, color="ink", hollow=f(a) == 1, r=3.0)
    c.label(X, r"x = z^{(0)}", pos="above right", gap=4.0)
    c.label(Z[1], r"z^{(1)}", pos="above left", gap=4.0)
    c.label(Y, r"y = z^{(2)}", pos="below left", gap=4.0)
    c.label((1, -1), "(1,-1)", pos="below right", gap=4.0, size="footnotesize")
