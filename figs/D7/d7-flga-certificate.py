"""D7, Chapter 10, fig:flga-certificate. The certificate for Mantel's theorem: matrix, list of graphs, values, bound.

The method: for each triangle-free graph on three vertices the part of the square is the mean of Q[a][b] over a random root and
a random order of the two other vertices, where the row is 0 for a neighbor of the root and 1 if not.
"""

from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure

from flagkit import graph

H = Fraction(1, 2)
Q = [[H, -H], [-H, H]]
GRAPHS = [[], [(0, 1)], [(0, 2), (1, 2)]]


def square(g):
    s = {tuple(sorted(e)) for e in g}
    v = [Q[tuple(sorted((r, x))) not in s][tuple(sorted((r, y))) not in s] for r, x, y in permutations(range(3))]
    return sum(v) / len(v)


DENSITY = [Fraction(len(g), 3) for g in GRAPHS]
SQUARE = [square(g) for g in GRAPHS]
VALUE = [a + b for a, b in zip(DENSITY, SQUARE, strict=True)]
assert SQUARE == [H, Fraction(-1, 6), Fraction(-1, 6)] and VALUE == [H, Fraction(1, 6), H]
assert Q[0][0] >= 0 and Q[0][0] * Q[1][1] - Q[0][1] ** 2 == 0
POS = {0: (0.0, 0.0), 1: (0.9, 0.0), 2: (0.45, 0.72)}
ALT = ("A flow from left to right. Left: the matrix Q with the rows and columns e and e bar, with the entries one half on the "
       "diagonal and minus one half beside it. Middle: the three triangle-free graphs on three vertices, each with the sum of its "
       "edge density and the part of the square: 0 plus one half is one half, one third minus one sixth is one sixth, two "
       "thirds minus one sixth is one half. Right: the largest value, B equal to one half.")


def tex(q):
    if q == 0:
        return "0"
    return ("-" if q < 0 else "") + rf"\tfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


@figure("d7-flga-certificate", size=(FULL, 2.1), aspect="equal", alt=ALT)
def certificate(c):
    u = 0.85
    for i in range(2):
        c.label((-0.35, 2.1 - u * (i + 0.5)), ("e", r"\bar e")[i], pos="center", size="footnotesize")
        c.label((u * (i + 0.5), 2.4), ("e", r"\bar e")[i], pos="center", size="footnotesize")
        for j in range(2):
            x, y = u * j, 2.1 - u * i
            c.polygon([(x, y), (x + u, y), (x + u, y - u), (x, y - u)], fill="accent!12" if i == j else "white",
                      color="muted", width=0.6)
            c.label((x + u / 2, y - u / 2), tex(Q[i][j]), pos="center", size="footnotesize")
    c.label((u, 0.0), "Q", pos="center")
    for k, g in enumerate(GRAPHS):
        y = 2.6 - 1.35 * k
        c.arrow((2.0, 1.25), (3.1, y), color="muted", width=0.8)
        graph(c, (3.4, y - 0.36), POS, g)
        sign = "+" if SQUARE[k] > 0 else "-"
        c.label((5.75, y), f"{tex(DENSITY[k])} {sign} {tex(abs(SQUARE[k]))} = {tex(VALUE[k])}", pos="center",
                color="accent" if VALUE[k] == max(VALUE) else "ink")
        c.arrow((7.0, y), (8.2, 1.25), color="accent" if VALUE[k] == max(VALUE) else "muted", width=0.8)
    c.label((9.0, 1.25), r"B = \tfrac12", pos="center", color="accent")
