"""A8, Chapter 3, fig:chor-idempotent. The central idempotents of C[S_3] on the regular representation.

The program builds the left regular representation of S_3 as 6 x 6 permutation matrices, forms
e_chi = (chi(1)/6) sum_g conj(chi(g)) L(g) for chi = 1, sgn and the plane character, and checks with exact fractions
that e_chi^2 = e_chi, that e_chi e_psi = 0 for chi != psi, that they add up to I, that they commute with every L(g),
and that their traces, which are their ranks, are 1, 1 and 4. In a basis adapted to the three images the matrices
are therefore diag(1, 0, 0, 0, 0, 0), diag(0, 1, 0, 0, 0, 0) and diag(0, 0, 1, 1, 1, 1), as drawn.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

G = [tuple(p) for p in itertools.permutations((0, 1, 2))]


def mul(g, h):
    return tuple(g[h[i]] for i in range(3))


def fixed(g):
    return sum(1 for i in range(3) if g[i] == i)


def sign(g):
    s = 1
    for i, j in itertools.combinations(range(3), 2):
        if g[i] > g[j]:
            s = -s
    return s


CHARS = [("1", lambda g: 1), (r"\operatorname{sgn}", sign), (r"\chi", lambda g: fixed(g) - 1)]


def L(g):
    m = [[0] * 6 for _ in range(6)]
    for j, h in enumerate(G):
        m[G.index(mul(g, h))][j] = 1
    return m


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(6)) for j in range(6)] for i in range(6)]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(6)] for i in range(6)]


ZERO = [[0] * 6 for _ in range(6)]
I6 = [[int(i == j) for j in range(6)] for i in range(6)]
E = []
for _, x in CHARS:
    e = ZERO
    for g in G:
        e = add(e, [[Fraction(x(G[0]) * x(g), 6) * v for v in row] for row in L(g)])
    E.append(e)
for i, a in enumerate(E):
    for j, b in enumerate(E):
        assert mm(a, b) == (a if i == j else ZERO)
    for g in G:
        assert mm(a, L(g)) == mm(L(g), a)
assert add(add(E[0], E[1]), E[2]) == I6
RANKS = [sum(e[i][i] for i in range(6)) for e in E]
assert RANKS == [1, 1, 4]
BLOCKS = [(0, 1), (1, 2), (2, 6)]

ALT = ("Three six by six grids joined by plus signs and followed by an equals sign and the identity grid. In the "
       "first grid only the top left diagonal cell is filled; in the second only the second diagonal cell; in the "
       "third the last four diagonal cells, inside an outlined four by four block. Below the grids stand e 1, "
       "e sgn and e chi with ranks 1, 1 and 4.")


def grid(c, x0, filled, block=None):
    s = 0.25
    for i in range(7):
        c.segment((x0 + i * s, 0), (x0 + i * s, 6 * s), color="light", width=0.4)
        c.segment((x0, i * s), (x0 + 6 * s, i * s), color="light", width=0.4)
    c.polygon([(x0, 0), (x0 + 6 * s, 0), (x0 + 6 * s, 6 * s), (x0, 6 * s)], color="muted", width=0.5)
    for i in filled:
        x, y = x0 + i * s, 6 * s - i * s
        c.polygon([(x + 0.03, y - 0.03), (x + s - 0.03, y - 0.03), (x + s - 0.03, y - s + 0.03),
                   (x + 0.03, y - s + 0.03)], fill="accent", color="accent", width=0.4)
    if block:
        a, b = block
        c.polygon([(x0 + a * s, 6 * s - a * s), (x0 + b * s, 6 * s - a * s), (x0 + b * s, 6 * s - b * s),
                   (x0 + a * s, 6 * s - b * s)], color="accent", width=0.8)


@figure("a8-chor-idempotent", size=(FULL, 1.55), alt=ALT)
def idempotent(c):
    for k, ((name, _), (a, b)) in enumerate(zip(CHARS, BLOCKS)):
        x0 = 2.1 * k
        grid(c, x0, range(a, b), (a, b) if b - a > 1 else None)
        c.label((x0 + 0.75, -0.3), rf"e_{{{name}}}", pos="center", size="footnotesize")
        c.label((x0 + 0.75, -0.65), rf"\operatorname{{rank}} {RANKS[k]}", pos="center", size="scriptsize",
                color="muted")
        c.label((x0 + 1.8, 0.75), "+" if k < 2 else "=", pos="center", size="normalsize")
    grid(c, 6.3, range(6))
    c.label((7.05, -0.3), "I", pos="center", size="footnotesize")
