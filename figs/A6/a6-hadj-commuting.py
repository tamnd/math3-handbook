"""A6, Chapter 6, fig:hadj-commuting. The matrices that commute with nilpotent Jordan matrices.

Left: for J = J_4(0), the 4 by 4 pattern with c_0, c_1, c_2, c_3 along the diagonals on and above the main one and 0
below. Right: for the blocks of sizes 2 and 1, the pattern [[a, b, c], [0, a, 0], [0, d, e]]. The program solves
XJ = JX for the n^2 entries of X by Gaussian elimination over the fractions, checks that the solution spaces have
dimensions 4 and 5 = sum min(p_i, p_j) for p = (2, 1), and that the two patterns, with any values of the letters,
commute with J and span the solution spaces.
"""

from fractions import Fraction as Fr
from itertools import product
import random

from mhb.figlib import FULL, figure


def jordan(sizes):
    n = sum(sizes)
    j = [[0] * n for _ in range(n)]
    s = 0
    for p in sizes:
        for i in range(s, s + p - 1):
            j[i][i + 1] = 1
        s += p
    return j


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def rank(rows):
    rows = [[Fr(x) for x in r] for r in rows]
    r = 0
    for col in range(len(rows[0]) if rows else 0):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col] / rows[r][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def commutant_dim(j):
    n = len(j)
    eqs = []
    for i, k in product(range(n), repeat=2):                 # (XJ - JX)_ik in the unknowns X_ab, index a n + b
        row = [0] * (n * n)
        for l in range(n):
            row[i * n + l] += j[l][k]
            row[l * n + k] -= j[i][l]
        eqs.append(row)
    return n * n - rank(eqs)


def toeplitz(c):
    n = len(c)
    return [[c[k - i] if k >= i else 0 for k in range(n)] for i in range(n)]


def pattern21(a, b, c, d, e):
    return [[a, b, c], [0, a, 0], [0, d, e]]


J4, J21 = jordan([4]), jordan([2, 1])
assert commutant_dim(J4) == 4
assert commutant_dim(J21) == 5 == sum(min(p, q) for p in (2, 1) for q in (2, 1))
rng = random.Random(6)
for _ in range(20):
    x = toeplitz([rng.randint(-5, 5) for _ in range(4)])
    assert mul(x, J4) == mul(J4, x)
    y = pattern21(*[rng.randint(-5, 5) for _ in range(5)])
    assert mul(y, J21) == mul(J21, y)
# the patterns span: their free letters are independent, 4 and 5 of them
assert rank([sum(toeplitz([int(i == t) for i in range(4)]), []) for t in range(4)]) == 4
assert rank([sum(pattern21(*[int(i == t) for i in range(5)]), []) for t in range(5)]) == 5

ALT = ("Two panels of matrices drawn as grids of cells. Left: a 4 by 4 grid. The cells on the main diagonal hold c 0, "
       "the cells on the next diagonal above hold c 1, then c 2, and the top right cell holds c 3. The diagonals are "
       "shaded in the accent colour, darker for the main one, and the cells below the main diagonal hold 0. Right: a "
       "3 by 3 grid with rows a, b, c; 0, a, 0; 0, d, e. The cells with letters are shaded, and a line separates the "
       "block of size 2 from the block of size 1.")

S = 0.42


def cell(c, i, j, text, shade):
    x0, y0 = j * S, -(i + 1) * S
    box = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
    if shade:
        c.region(box, color="accent", k=shade)
    c.path(box, closed=True, color="muted", width=0.4)
    c.label((x0 + S / 2, y0 + S / 2), text, pos="center", gap=0, size="scriptsize",
            color="ink" if shade else "muted")


@figure("a6-hadj-commuting", size=(FULL, 1.9), panels=2, alt=ALT)
def commuting(a, b):
    for i, k in product(range(4), repeat=2):
        cell(a, i, k, f"c_{k - i}" if k >= i else "0", [0.55, 0.7, 0.8, 0.88][k - i] if k >= i else 0)
    a.label((2 * S, 0.25), r"XJ_4(0) = J_4(0)X", pos="center", size="footnotesize")
    a.label((4 * S + 0.2, -2 * S), r"4 \text{ free entries}", pos="right", size="footnotesize", color="accent")

    pat = pattern21("a", "b", "c", "d", "e")
    for i, k in product(range(3), repeat=2):
        t = pat[i][k]
        cell(b, i, k, t if t else "0", 0.75 if t else 0)
    b.path([(2 * S, 0.05), (2 * S, -3 * S - 0.05)], color="ink", width=0.6)
    b.path([(-0.05, -2 * S), (3 * S + 0.05, -2 * S)], color="ink", width=0.6)
    b.label((1.5 * S, 0.25), r"\text{blocks } 2,\ 1", pos="center", size="footnotesize")
    b.label((3 * S + 0.2, -1.5 * S), r"2 + 1 + 1 + 1 = 5", pos="right", size="footnotesize", color="accent")
