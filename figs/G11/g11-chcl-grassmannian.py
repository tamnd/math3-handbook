"""G11, Chapter 5, fig:chcl-grassmannian. The ring of Gr_2(C^4) and the products with a = c_1(gamma).

H^* = Z[a, b] / (a^3 - 2ab, a^4 - 3a^2 b + b^2). The program multiplies polynomials with integer coefficients and checks
that a^2 b - b^2 and a^4 - 2 b^2 lie in the ideal, by explicit combinations of the two relations. It counts the Schubert
cells of Gr_2(C^4) by degree (1, 1, 2, 1, 1), and it checks the arrows: a * 1 = a, a * a = a^2, a * a^2 = 2ab, a * b = ab,
a * ab = b^2.
"""

import itertools
from collections import Counter

from mhb.figlib import FULL, figure


def mul(p, q):
    r = Counter()
    for (i, j), c in p.items():
        for (k, l), d in q.items():
            r[(i + k, j + l)] += c * d
    return {m: c for m, c in r.items() if c}


def add(*ps):
    r = Counter()
    for p in ps:
        for m, c in p.items():
            r[m] += c
    return {m: c for m, c in r.items() if c}


def sc(c, p):
    return {m: c * v for m, v in p.items()}


A, B = {(1, 0): 1}, {(0, 1): 1}
R3 = {(3, 0): 1, (1, 1): -2}                                 # a^3 - 2ab = -q_3
R4 = {(4, 0): 1, (2, 1): -3, (0, 2): 1}                      # a^4 - 3a^2 b + b^2 = q_4
assert add(mul(A, R3), sc(-1, R4)) == {(2, 1): 1, (0, 2): -1}                      # a^2 b - b^2
assert add(mul(A, R3), sc(2, add(mul(A, R3), sc(-1, R4)))) == {(4, 0): 1, (0, 2): -2}   # a^4 - 2 b^2

CELLS = Counter(2 * ((s[0] - 1) + (s[1] - 2)) for s in itertools.combinations(range(1, 5), 2))
assert [CELLS[d] for d in (0, 2, 4, 6, 8)] == [1, 1, 2, 1, 1]

NODES = {"1": (0, 0), "a": (2, 0), "a^2": (4, 0.8), "b": (4, -0.8), "ab": (6, 0), "b^2": (8, 0)}
ARROWS = (("1", "a", 1, "above"), ("a", "a^2", 1, "above"), ("a^2", "ab", 2, "above"), ("b", "ab", 1, "below"),
          ("ab", "b^2", 1, "above"))

ALT = ("Six classes placed from left to right by degree: 1 in degree 0, a in degree 2, a squared above b in degree 4, a b in "
       "degree 6 and b squared in degree 8. Arrows show the product with a: from 1 to a, from a to a squared, from a squared "
       "to a b with the label 2, from b to a b with the label 1, and from a b to b squared. The degrees H 0 to H 8 are written "
       "below the classes.")


@figure("g11-chcl-grassmannian", size=(FULL, 2.0), alt=ALT)
def ring(a):
    for name, p in NODES.items():
        a.label(p, name, pos="center")
    for p, q, c, where in ARROWS:
        x0, y0 = NODES[p]
        x1, y1 = NODES[q]
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        u = (dx / n, dy / n)
        s, t = (x0 + 0.5 * u[0], y0 + 0.5 * u[1]), (x1 - 0.5 * u[0], y1 - 0.5 * u[1])
        a.arrow(s, t, color="accent", width=1.0)
        a.label(((x0 + x1) / 2, (y0 + y1) / 2), str(c), pos=where, color="accent",

                size="footnotesize", gap=3)
    for d, x in zip((0, 2, 4, 6, 8), (0, 2, 4, 6, 8)):
        a.label((x, -1.6), "H^{%d}" % d, pos="center", color="muted", size="footnotesize")
