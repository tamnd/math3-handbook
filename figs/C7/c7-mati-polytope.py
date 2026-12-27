"""C7, Chapter 8, fig:mati-polytope. The matroid polytope of a triangle: the unit cube without one corner.

The program lists the seven forests, checks that they are the integer points of x(S) <= r(S), and computes the corners
of the polytope as the points where three independent inequalities are tight."""

from fractions import Fraction
from itertools import combinations, product

from mhb.figlib import FULL, figure

SETS = [s for k in range(1, 4) for s in combinations(range(3), k)]
ROWS = [([-1 if i == j else 0 for i in range(3)], 0) for j in range(3)]
ROWS += [([1 if i in s else 0 for i in range(3)], min(len(s), 2)) for s in SETS]


def solve(rows):
    m = [[Fraction(x) for x in a] + [Fraction(b)] for a, b in rows]
    for i in range(3):
        p = next((r for r in range(i, 3) if m[r][i]), None)
        if p is None:
            return None
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(3):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i])]
    return tuple(r[3] for r in m)


def inside(x):
    return all(sum(p * q for p, q in zip(a, x)) <= b for a, b in ROWS)


CORNERS = {x for t in combinations(ROWS, 3) if (x := solve(t)) and inside(x)}
assert CORNERS == {p for p in product((0, 1), repeat=3) if sum(p) < 3} and len(CORNERS) == 7
O, A, B, C = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
AB, AC, BC = (1, 1, 0), (1, 0, 1), (0, 1, 1)

ALT = ("A cube without the corner where all three coordinates are 1. The remaining corners are the empty set, a, b, c, ab, ac and bc. The "
       "triangle with the corners ab, ac, bc is colored. The three edges from the empty set are dotted, because they are behind.")


@figure("c7-mati-polytope", size=(FULL * 0.6, 2.5), view=(35, 22), alt=ALT)
def polytope(c):
    for p in (A, B, C):
        c.segment3(O, p, color="muted", width=0.8, dash="dotted")
    c.polygon3([AB, AC, BC], k=0.75, opacity=0.8, edge=None)
    for p, q in ((A, AB), (AB, B), (B, BC), (BC, C), (C, AC), (AC, A)):
        c.segment3(p, q, color="ink", width=1.1)
    for p, q in ((AB, AC), (AC, BC), (BC, AB)):
        c.segment3(p, q, color="accent", width=1.8)
    for p, name, pos in ((O, "\\emptyset", "above right"), (A, "a", "left"), (B, "b", "right"), (C, "c", "above")):
        c.point(p, name, pos=pos, color="ink", size="footnotesize")
    for p, name, pos in ((AB, "ab", "below"), (AC, "ac", "above left"), (BC, "bc", "above right")):
        c.point(p, name, pos=pos, color="accent", size="footnotesize")
