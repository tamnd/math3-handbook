"""A6, Chapter 4, fig:pidm-jordan. From the Smith normal form of xI - C to the Jordan form of C.

C is the matrix of ex:pidm-canonical-four. The program checks the rank counts of prop:canf-block-count with exact
integer ranks: rank(C - I) = 2 and rank((C - I)^2) = 1 give two blocks for the eigenvalue 1, one of them of size at
least 2, and rank(C + I) = 3 gives one block for -1; the sizes add up to 4, so the blocks are J_1(1), J_2(1),
J_1(-1). It also checks that the product (x - 1)^2 (x + 1) of the last invariant factor kills C and that
(x - 1)(x + 1) does not, so it is the minimal polynomial, and that the product of the elementary divisors has degree 4.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

C = [[0, 1, 0, 0], [-1, 2, 0, 0], [0, 0, 1, 0], [3, -1, 2, -1]]
I4 = [[int(i == j) for j in range(4)] for i in range(4)]


def add(a, b, s=1):
    return [[a[i][j] + s * b[i][j] for j in range(4)] for i in range(4)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def rank(m):
    m = [[Fraction(x) for x in row] for row in m]
    r = 0
    for col in range(4):
        piv = next((i for i in range(r, 4) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(4):
            if i != r and m[i][col] != 0:
                q = m[i][col] / m[r][col]
                m[i] = [m[i][j] - q * m[r][j] for j in range(4)]
        r += 1
    return r


CmI, CpI = add(C, I4, -1), add(C, I4)
assert rank(CmI) == 2 and rank(mul(CmI, CmI)) == 1 and rank(CpI) == 3
blocks_1 = 4 - rank(CmI)
blocks_1_ge2 = rank(CmI) - rank(mul(CmI, CmI))
assert (blocks_1, blocks_1_ge2) == (2, 1)
assert rank(mul(CmI, mul(CmI, CmI))) == 1
assert all(x == 0 for row in mul(mul(CmI, CmI), CpI) for x in row)
assert any(x != 0 for row in mul(CmI, CpI) for x in row)
SIZES = [1, 2, 1]
EIG = [1, 1, -1]
assert sum(SIZES) == 4
J = [[0] * 4 for _ in range(4)]
k = 0
for s, lam in zip(SIZES, EIG):
    for i in range(s):
        J[k + i][k + i] = lam
        if i + 1 < s:
            J[k + i][k + i + 1] = 1
    k += s
JmI, JpI = add(J, I4, -1), add(J, I4)
assert (rank(JmI), rank(mul(JmI, JmI)), rank(JpI)) == (rank(CmI), rank(mul(CmI, CmI)), rank(CpI))

ALT = ("Three panels joined by arrows. Left: a 4 by 4 diagonal matrix with the entries 1, 1, x - 1 and "
       "(x - 1)^2 (x + 1). Middle: the elementary divisors in two groups, x - 1 and (x - 1)^2 for the eigenvalue 1, "
       "and x + 1 for the eigenvalue -1. Right: the 4 by 4 Jordan form, with a block of size 1 for the eigenvalue 1, "
       "a block of size 2 with a 1 above the diagonal for the eigenvalue 1, and a block of size 1 for -1; the blocks "
       "are tinted.")

S = 0.62
DIAG = ["1", "1", "x - 1", "(x - 1)^2(x + 1)"]


def cell(c, x, y, s, text, tint=None, size="scriptsize"):
    if tint:
        c.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color=tint)
    c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color="muted", width=0.4)
    if text:
        c.label((x + s / 2, y + s / 2), text, pos="center", size=size, gap=0)


@figure("a6-pidm-jordan", size=(FULL, 1.9), alt=ALT)
def jordan(c):
    widths = [0.45, 0.45, 0.85, 1.9]
    xs = [sum(widths[:k]) for k in range(5)]
    for i in range(4):
        for j in range(4):
            x, y = xs[j], -(i + 1) * S
            c.path([(x, y), (xs[j + 1], y), (xs[j + 1], y + S), (x, y + S)], closed=True, color="muted", width=0.4)
        c.label(((xs[i] + xs[i + 1]) / 2, -(i + 0.5) * S), DIAG[i], pos="center", size="scriptsize", gap=0,
                color="series1" if i >= 2 else "ink")
    W = xs[4] / 4
    x1 = 4 * W + 0.4
    c.arrow((x1, -2 * S), (x1 + 0.6, -2 * S), color="muted", width=0.6)
    xm = x1 + 0.9
    c.label((xm, -0.6 * S), r"\lambda = 1:", pos="right", size="scriptsize", gap=0, color="series1")
    c.label((xm + 0.2, -1.4 * S), r"x - 1,\ (x - 1)^2", pos="right", size="scriptsize", gap=0)
    c.label((xm, -2.6 * S), r"\lambda = -1:", pos="right", size="scriptsize", gap=0, color="series2")
    c.label((xm + 0.2, -3.4 * S), r"x + 1", pos="right", size="scriptsize", gap=0)
    x2 = xm + 2.4
    c.arrow((x2, -2 * S), (x2 + 0.6, -2 * S), color="muted", width=0.6)
    x3 = x2 + 0.9
    starts = [0, 1, 3]
    for s, lam, k0 in zip(SIZES, EIG, starts):
        col = "series1" if lam == 1 else "series2"
        c.region([(x3 + k0 * S, -k0 * S), (x3 + (k0 + s) * S, -k0 * S), (x3 + (k0 + s) * S, -(k0 + s) * S),
                  (x3 + k0 * S, -(k0 + s) * S)], color=col)
    for i in range(4):
        for j in range(4):
            cell(c, x3 + j * S, -(i + 1) * S, S, str(J[i][j]) if J[i][j] or i == j else "")
