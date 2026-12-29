"""D9, Chapter 2, fig:infl-edges. The cube {-1,1}^3 with the values of the majority of three bits. The edges whose two
ends have different values are thick.

The program finds these edges, checks that there are 6 of the 12 edges, 2 in each direction, and that n times the
share of these edges, 3 * 6/12 = 3/2, is the total influence of the majority.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import figure, style

PTS = list(product([1, -1], repeat=3))


def maj(x):
    return 1 if sum(x) > 0 else -1


EDGES = [(x, x[:i] + (-x[i],) + x[i + 1:], i) for x in PTS for i in range(3) if x[i] == 1]
assert len(EDGES) == 12
BOUND = [e for e in EDGES if maj(e[0]) != maj(e[1])]
assert len(BOUND) == 6 and all(sum(1 for e in BOUND if e[2] == i) == 2 for i in range(3))
INF = [Fraction(sum(1 for x in PTS if maj(x) != maj(x[:i] + (-x[i],) + x[i + 1:])), 8) for i in range(3)]
assert INF == [Fraction(1, 2)] * 3 and sum(INF) == 3 * Fraction(len(BOUND), len(EDGES)) == Fraction(3, 2)


def P(x):
    """Oblique view: x_1 to the right, x_2 up, x_3 into the page."""
    return (1.25 * x[0] + 0.55 * x[2], 1.05 * x[1] + 0.4 * x[2])


def name(x):
    return "".join("{+}" if t == 1 else "{-}" for t in x)


ALT = ("A cube drawn in the plane with eight corners. Each corner has a label of three signs. The four corners "
       "with at least two minus signs are filled dots, the others are hollow. Six edges are thick and colored: "
       "they join a filled corner to a hollow corner. The other six edges are thin and grey.")


@figure("d9-infl-edges", size=(3.2, 2.3), alt=ALT)
def edges(c):
    for x, y, _ in EDGES:
        if (x, y, _) in BOUND:
            c.segment(P(x), P(y), color="accent", width=2.0)
        else:
            c.segment(P(x), P(y), color="muted", width=style.CTRL)
    for x in PTS:
        p = P(x)
        c.point(p, color="ink", hollow=maj(x) == 1, r=2.8)
        ang = {(1, 1): 30, (-1, 1): 150, (-1, -1): 210, (1, -1): 330}[(x[0], x[1])]
        if x in ((1, 1, -1), (-1, -1, 1)):     # the two corners inside the outline: between their edges
            ang = 330 if x[0] == 1 else 150
        c.label(p, name(x), pos=ang, gap=4.0, size="footnotesize")
