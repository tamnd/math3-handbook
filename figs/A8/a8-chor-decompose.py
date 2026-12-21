"""A8, Chapter 3, fig:chor-decompose. Functions on the six edges of a tetrahedron, one from each part of 1 + chi_2 + chi_3.

S_4 permutes the vertices 1, 2, 3, 4 and so the six edges. The program builds the action on functions on edges,
(g h)(e) = h(g^-1 e), checks that the permutation character on edges is 6, 2, 2, 0, 0 = 1 + chi_2 + chi_3, and applies
the projections p_chi = (chi(1)/24) sum_g chi(g) g. It checks that the constant function is fixed by p_1, that the
middle function is fixed by p_{chi_2}, and that the right function, {i, j} -> f(i) + f(j) for f = (1, 1, -1, -1), is
fixed by p_{chi_3}, while the other projections kill each of them.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

PERMS = [dict(zip((1, 2, 3, 4), p)) for p in itertools.permutations((1, 2, 3, 4))]
EDGES = [frozenset(e) for e in itertools.combinations((1, 2, 3, 4), 2)]


def fixed(g):
    return sum(1 for i in g if g[i] == i)


def chi2(g):
    # the degree 2 character: 2 on 1 and on double transpositions, -1 on 3-cycles, 0 on odd permutations
    f, sq = fixed(g), {i: g[g[i]] for i in g}
    if f == 4:
        return 2
    if f == 0 and fixed(sq) == 4:
        return 2
    if f == 1:
        return -1
    return 0


CHARS = {"1": lambda g: 1, "chi2": chi2, "chi3": lambda g: fixed(g) - 1}
EDGE_CHAR = [sum(1 for e in EDGES if frozenset(g[i] for i in e) == e) for g in PERMS]
for k, g in enumerate(PERMS):
    assert EDGE_CHAR[k] == sum(x(g) for x in CHARS.values())


def act(g, h):
    inv = {v: k for k, v in g.items()}
    return {e: h[frozenset(inv[i] for i in e)] for e in EDGES}


def project(name, h):
    x = CHARS[name]
    out = {e: Fraction(0) for e in EDGES}
    for g in PERMS:
        gh = act(g, h)
        for e in EDGES:
            out[e] += Fraction(x({1: 1, 2: 2, 3: 3, 4: 4}) * x(g), 24) * gh[e]
    return out


def E(i, j):
    return frozenset((i, j))


CONST = {e: 1 for e in EDGES}
MIDDLE = {E(1, 2): 1, E(3, 4): 1, E(1, 3): -1, E(2, 4): -1, E(1, 4): 0, E(2, 3): 0}
F = {1: 1, 2: 1, 3: -1, 4: -1}
RIGHT = {e: sum(F[i] for i in e) for e in EDGES}
assert RIGHT == {E(1, 2): 2, E(3, 4): -2, E(1, 3): 0, E(1, 4): 0, E(2, 3): 0, E(2, 4): 0}
assert sum(MIDDLE.values()) == 0
for h, name in ((CONST, "1"), (MIDDLE, "chi2"), (RIGHT, "chi3")):
    for other in CHARS:
        p = project(other, h)
        assert p == (h if other == name else {e: 0 for e in EDGES}), (name, other)

ALT = ("Three drawings of a tetrahedron with vertices 1 to 4 and a number on each of its six edges. Left: every "
       "edge carries 1. Middle: edges 12 and 34 carry 1, edges 13 and 24 carry minus 1, edges 14 and 23 carry 0. "
       "Right: edge 12 carries 2, edge 34 carries minus 2, and the other four edges carry 0. Edges with the value 0 "
       "are dashed.")

POS = {1: (0.0, 1.15), 2: (-1.0, -0.58), 3: (1.0, -0.58), 4: (0.0, 0.05)}
TITLES = [r"1", r"\chi_2", r"\chi_3"]


@figure("a8-chor-decompose", size=(FULL, 1.9), alt=ALT)
def decompose(c):
    for k, h in enumerate((CONST, MIDDLE, RIGHT)):
        dx = 3.3 * k
        for e in EDGES:
            i, j = sorted(e)
            p = (POS[i][0] + dx, POS[i][1])
            q = (POS[j][0] + dx, POS[j][1])
            v = h[e]
            c.segment(p, q, color="accent" if v else "muted", width=0.9 if v else 0.5,
                      dash="solid" if v else "dashed")
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(v), size="scriptsize")
        for i, (x, y) in POS.items():
            c.point((x + dx, y), label=str(i), pos={1: "above", 2: "left", 3: "right", 4: "below"}[i], r=1.6,
                    size="scriptsize")
        c.label((dx, -1.05), TITLES[k], pos="center", size="footnotesize")
