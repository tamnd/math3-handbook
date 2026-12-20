"""A6, Chapter 11, fig:artw-opening. The ring C[S_3] acting on itself, as a 6 by 6 matrix in blocks 1, 1, 2, 2.

The program computes over Q, a subfield of C, so the result holds over C. It builds Q[S_3] with exact fractions, and the
central idempotents e_1 = (1/6) sum g, e_2 = (1/6) sum sgn(g) g and e_3 = 1 - e_1 - e_2. It takes the idempotent f = e_3
(1 + t)/2, with t = (0 1), and an element u = f g (e_3 - f) for which x -> x u maps R f onto R (e_3 - f). In the basis
e_1, e_2, f, c f, u, c u (c the 3-cycle) it checks that the left multiplication by each g is block diagonal with blocks
1, 1, 2, 2, and that the two 2 by 2 blocks are equal. So C[S_3] = C x C x M_2(C), and 6 = 1 + 1 + 4.
"""

from fractions import Fraction as Fr
from itertools import permutations

from mhb.figlib import FULL, figure

G = list(permutations(range(3)))
IDX = {g: i for i, g in enumerate(G)}


def mul(p, q):  # p after q
    return tuple(p[q[x]] for x in range(3))


def sgn(p):
    return (-1) ** sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])


def prod(x, y):
    z = [Fr(0)] * 6
    for a in range(6):
        for b in range(6):
            if x[a] and y[b]:
                z[IDX[mul(G[a], G[b])]] += x[a] * y[b]
    return z


def basis(g):
    v = [Fr(0)] * 6
    v[IDX[g]] = Fr(1)
    return v


def add(x, y, s=1):
    return [a + s * b for a, b in zip(x, y)]


def solve(cols, v):
    """The coordinates of v in the basis cols (6 vectors of length 6), by Gauss-Jordan elimination."""
    m = [[cols[j][i] for j in range(6)] + [v[i]] for i in range(6)]
    for c in range(6):
        p = next(r for r in range(c, 6) if m[r][c] != 0)
        m[c], m[p] = m[p], m[c]
        m[c] = [a / m[c][c] for a in m[c]]
        for r in range(6):
            if r != c and m[r][c] != 0:
                m[r] = [a - m[r][c] * b for a, b in zip(m[r], m[c])]
    return [m[i][6] for i in range(6)]


ONE = basis((0, 1, 2))
T, C = (1, 0, 2), (1, 2, 0)
E1 = [Fr(1, 6)] * 6
E2 = [Fr(sgn(g), 6) for g in G]
E3 = add(add(ONE, E1, -1), E2, -1)
F = prod(E3, [x / 2 for x in add(ONE, basis(T))])
assert prod(F, F) == F
G3 = add(E3, F, -1)
U = next(u for u in (prod(prod(F, basis(g)), G3) for g in G) if any(u))
BASIS = [E1, E2, F, prod(basis(C), F), U, prod(basis(C), U)]
BLOCKS = [(0, 1), (1, 2), (2, 4), (4, 6)]
for g in G:
    mat = [solve(BASIS, prod(basis(g), b)) for b in BASIS]  # mat[j] = the coordinates of g b_j
    for j in range(6):
        for i in range(6):
            same = any(lo <= i < hi and lo <= j < hi for lo, hi in BLOCKS)
            assert same or mat[j][i] == 0
    assert all(mat[j][i] == mat[j + 2][i + 2] for i in (2, 3) for j in (2, 3))
assert sum((hi - lo) ** 2 for lo, hi in BLOCKS[:3]) == 6

ALT = ("A 6 by 6 grid of cells. Along the diagonal are four shaded blocks: a 1 by 1 block labelled epsilon of x, a "
       "1 by 1 block labelled sgn of x, and two 2 by 2 blocks, each labelled rho of x. All other cells are empty. On "
       "the right: C of S 3 is isomorphic to C times C times M 2 of C, and 6 = 1 + 1 + 4.")

S = 0.42


@figure("a6-artw-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    names = [r"\varepsilon(x)", r"\operatorname{sgn}(x)", r"\rho(x)", r"\rho(x)"]
    colors = ["accent", "ink", "accent", "accent"]
    for (lo, hi), name, col in zip(BLOCKS, names, colors):
        c.region([(lo * S, -lo * S), (hi * S, -lo * S), (hi * S, -hi * S), (lo * S, -hi * S)], color=col, k=0.8,
                 edge=col)
        c.label(((lo + hi) / 2 * S, -(lo + hi) / 2 * S), name, pos="center", size="scriptsize")
    for i in range(7):
        c.path([(i * S, 0), (i * S, -6 * S)], color="light", width=0.4)
        c.path([(0, -i * S), (6 * S, -i * S)], color="light", width=0.4)
    c.label((6 * S + 0.5, -2.0 * S), r"\mathbb{C}[S_3] \cong \mathbb{C} \times \mathbb{C} \times M_2(\mathbb{C})",
            pos="right", size="footnotesize")
    c.label((6 * S + 0.5, -4.0 * S), r"6 = 1^2 + 1^2 + 2^2", pos="right", size="footnotesize")
