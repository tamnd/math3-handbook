"""D7, Chapter 10, fig:flga-product. The product of the flags alpha_1 and alpha_2 in the class of triangle-free graphs.

The method: the root is 0, alpha_1 has the vertices 1 = z, 2 = w and the edge 01, alpha_2 has the vertices 3 = x, 4 = y and
the edge 34. All sets of new edges between {1, 2} and {3, 4} without a triangle give the flags of size 5 in the product. The
coefficient of a flag is the part of the ordered splits of its four nonroots that give alpha_1 and alpha_2.
"""

from fractions import Fraction
from itertools import combinations, product

from mhb.figlib import FULL, figure

from flagkit import graph, isomorphic, triangle_free

BASE = [(0, 1), (3, 4)]
CROSS = [[], [(1, 3)], [(1, 3), (2, 4)], [(2, 3)], [(1, 3), (2, 3)]]


def induced(edges, first, second):
    """Do the root and the pair first span alpha_1, and the root and second span alpha_2?"""
    s = {tuple(sorted(e)) for e in edges}

    def spans(p):
        return sorted(tuple(sorted(e)) for e in combinations((0, *p), 2) if tuple(sorted(e)) in s)
    one = len(spans(first)) == 1 and spans(first)[0][0] == 0
    two = len(spans(second)) == 1 and spans(second)[0][0] != 0
    return one and two


def coefficient(edges):
    good = sum(induced(edges, p, [v for v in (1, 2, 3, 4) if v not in p]) for p in combinations((1, 2, 3, 4), 2))
    return Fraction(good, 6)


FOUND = []
for bits in product((0, 1), repeat=4):
    new = [e for e, b in zip([(1, 3), (1, 4), (2, 3), (2, 4)], bits, strict=True) if b]
    if triangle_free(BASE + new) and not any(isomorphic(5, BASE + new, BASE + f, 1) for f in FOUND):
        FOUND.append(new)
assert len(FOUND) == 5 and all(any(isomorphic(5, BASE + f, BASE + g, 1) for g in FOUND) for f in CROSS)
assert [coefficient(BASE + f) for f in CROSS] == [Fraction(1, 6)] * 3 + [Fraction(1, 3)] * 2
POS = {0: (0.0, -0.75), 1: (-0.45, 0.0), 2: (-0.45, 0.8), 3: (0.45, 0.0), 4: (0.45, 0.8)}
ALT = ("An equation of pictures. Left: the flag with a square root joined to one of two vertices, times the flag with an edge "
       "between two vertices and a separate root. Right: one sixth times three flags on five vertices plus one third times two "
       "flags on five vertices. The new edges between the two old parts are colored.")


@figure("d7-flga-product", size=(FULL, 1.0), aspect="equal", alt=ALT)
def multiply(c):
    graph(c, (0.45, 0), {v: POS[v] for v in (0, 1, 2)}, [(0, 1)], roots=(0,))
    c.label((0.85, 0.1), r"\cdot", pos="center")
    graph(c, (1.15, 0), {v: POS[v] for v in (0, 3, 4)}, [(3, 4)], roots=(0,))
    c.label((2.05, 0.1), "=", pos="center")
    x = 3.55
    for i, new in enumerate(CROSS):
        if i in (0, 3):
            c.label((x - 0.85, 0.1), r"\tfrac16\Bigl(" if i == 0 else r"\tfrac13\Bigl(", pos="center")
        graph(c, (x, 0), POS, BASE + new, roots=(0,), new=new)
        if i in (2, 4):
            c.label((x + 0.75, 0.1), r"\Bigr)", pos="center")
            if i == 2:
                c.label((x + 1.1, 0.1), "+", pos="center")
            x += 2.7
        else:
            c.label((x + 0.75, 0.1), "+", pos="center")
            x += 1.5
