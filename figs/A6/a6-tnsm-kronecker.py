"""A6, Chapter 5, fig:tnsm-kronecker. The matrix units E_ij ⊗ E_kl of M_2(k) ⊗ M_2(k) as the cells of a 4 by 4 matrix.

The program forms the Kronecker product of all pairs of 2 by 2 matrix units, with exact integers, and checks that
E_ij ⊗ E_kl is the 4 by 4 matrix unit in row 2(i - 1) + k and column 2(j - 1) + l, so that the 16 products are the
16 matrix units of M_4(k). It checks the product rule (A ⊗ B)(C ⊗ D) = AC ⊗ BD on all 256 pairs of products of matrix
units, and the example (E_12 ⊗ E_21)(E_21 ⊗ E_11) = E_11 ⊗ E_21 = E_21 of M_4.
"""

from itertools import product

from mhb.figlib import FULL, figure


def unit(i, j, n):
    return tuple(tuple(1 if (r, s) == (i - 1, j - 1) else 0 for s in range(n)) for r in range(n))


def kron(a, b):
    m, p = len(a), len(b)
    return tuple(tuple(a[r // p][s // p] * b[r % p][s % p] for s in range(m * p)) for r in range(m * p))


def mat(a, b):
    n = len(a)
    return tuple(tuple(sum(a[r][t] * b[t][s] for t in range(n)) for s in range(n)) for r in range(n))


IDX = list(product((1, 2), repeat=4))
for i, j, k, l in IDX:
    assert kron(unit(i, j, 2), unit(k, l, 2)) == unit(2 * (i - 1) + k, 2 * (j - 1) + l, 4)
assert len({kron(unit(i, j, 2), unit(k, l, 2)) for i, j, k, l in IDX}) == 16
for (i, j, k, l), (i2, j2, k2, l2) in product(IDX, IDX):
    A, B, C, D = unit(i, j, 2), unit(k, l, 2), unit(i2, j2, 2), unit(k2, l2, 2)
    assert mat(kron(A, B), kron(C, D)) == kron(mat(A, C), mat(B, D))
assert mat(kron(unit(1, 2, 2), unit(2, 1, 2)), kron(unit(2, 1, 2), unit(1, 1, 2))) == kron(unit(1, 1, 2), unit(2, 1, 2))
assert kron(unit(1, 1, 2), unit(2, 1, 2)) == unit(2, 1, 4)

ALT = ("A 4 by 4 grid of cells, cut by heavy lines into four 2 by 2 blocks, each block tinted in its own colour. The "
       "block in place (i, j) holds the four cells E_ij ⊗ E_kl, with k giving the row and l the column inside the "
       "block. Each cell is labelled with its pair of matrix units, so the 16 products of matrix units fill the 16 "
       "places of a 4 by 4 matrix, once each.")

COL = {(1, 1): "series1", (1, 2): "series2", (2, 1): "series3", (2, 2): "series4"}


@figure("a6-tnsm-kronecker", size=(FULL * 0.8, 2.9), alt=ALT)
def kronecker(c):
    w, h = 1.6, 0.8
    for (i, j), col in COL.items():
        x0, y0 = 2 * (j - 1) * w, -2 * i * h
        c.region([(x0, y0), (x0 + 2 * w, y0), (x0 + 2 * w, y0 + 2 * h), (x0, y0 + 2 * h)], color=col)
    for t in range(5):
        heavy = t in (0, 2, 4)
        c.segment((t * w, 0), (t * w, -4 * h), color="ink" if heavy else "muted", width=1.0 if heavy else 0.4)
        c.segment((0, -t * h), (4 * w, -t * h), color="ink" if heavy else "muted", width=1.0 if heavy else 0.4)
    for i, j, k, l in IDX:
        r, s = 2 * (i - 1) + k, 2 * (j - 1) + l
        c.label(((s - 0.5) * w, -(r - 0.5) * h), rf"E_{{{i}{j}}} \otimes E_{{{k}{l}}}", pos="center",
                size="scriptsize", gap=0)
    for s in range(1, 5):
        c.label(((s - 0.5) * w, 0.25), str(s), pos="center", size="scriptsize", color="muted", gap=0)
        c.label((-0.25, -(s - 0.5) * h), str(s), pos="center", size="scriptsize", color="muted", gap=0)
