"""D6, Chapter 3, fig:hinn-triangular. The matrix R of the power sums p_lambda in the basis m_mu for n = 5.

R[lambda][mu] counts the maps f from the places of lambda to the places of mu such that the parts lambda_i with
f(i) = j have the sum mu_j. The program counts these maps for all partitions of 5, in the order of dominance
(a chain for n = 5). It checks that R[lambda][mu] = 0 unless lambda <= mu, that R[lambda][lambda] is the product
of the factorials m_i(lambda)!, and that each row sums to the coefficient sum p_lambda(1, ..., 1) seen through
the m_mu, which is the number of all maps with the right sums.
"""

from itertools import product
from math import factorial, prod

from mhb.figlib import FULL, figure, style, tint

PARTS = [(5,), (4, 1), (3, 2), (3, 1, 1), (2, 2, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)]


def R(lam, mu):
    count = 0
    for f in product(range(len(mu)), repeat=len(lam)):
        sums = [0] * len(mu)
        for i, j in enumerate(f):
            sums[j] += lam[i]
        if tuple(sums) == mu:
            count += 1
    return count


def dominated(lam, mu):
    a = b = 0
    for k in range(max(len(lam), len(mu))):
        a += lam[k] if k < len(lam) else 0
        b += mu[k] if k < len(mu) else 0
        if a > b:
            return False
    return True


TABLE = [[R(l, m) for m in PARTS] for l in PARTS]
for i, l in enumerate(PARTS):
    for j, m in enumerate(PARTS):
        if not dominated(l, m):
            assert TABLE[i][j] == 0
    assert TABLE[i][i] == prod(factorial(l.count(v)) for v in set(l))
    # the order is a chain, so dominance is the same as i >= j
    assert all(dominated(l, m) == (i >= j) for j, m in enumerate(PARTS))
assert TABLE[2][1] == 0 and TABLE[4][3] == 0  # below the diagonal, and still R = 0
assert sum(v == 0 for i in range(7) for j in range(i) for v in [TABLE[i][j]]) == 2
assert TABLE[6] == [1, 5, 10, 20, 30, 60, 120]

S = 0.34


def name(p):
    return "".join(str(v) for v in p)


ALT = ("A square table of seven rows and seven columns. Rows and columns are labelled by the partitions of 5 in "
       "the order 5, 41, 32, 311, 221, 2111, 11111. The entry in row lambda and column mu is the coefficient of "
       "m_mu in p_lambda. All entries above the diagonal are 0 and are left white. The diagonal holds 1, 1, 1, 2, 2, "
       "6, 120. Below the diagonal most entries are positive and shaded. Two are 0: row 32 with column 41, and "
       "row 221 with column 311.")


@figure("d6-hinn-triangular", size=(FULL * 0.62, 3.0), alt=ALT)
def triangular(c):
    n = len(PARTS)
    for i in range(n):
        c.label((-0.1, -i * S - S / 2), name(PARTS[i]), pos="left", size="footnotesize", color="muted")
        c.label((i * S + S / 2, 0.14), name(PARTS[i]), pos="center", size="scriptsize", color="muted")
        for j in range(n):
            v = TABLE[i][j]
            x, y = j * S, -i * S
            if v == 0:
                fill = "white"
            elif i == j:
                fill = tint("accent", 0.35)
            else:
                fill = tint("accent", 0.75)
            c.rounded_rect(x, y - S, x + S, y, 0.0, fill=fill, color="ink", width=style.CTRL)
            c.label((x + S / 2, y - S / 2), str(v), pos="center", size="scriptsize" if v >= 100 else "footnotesize",
                    color="muted" if v == 0 else "ink")
