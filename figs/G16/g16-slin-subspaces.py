"""G16, Chapter 1, fig:slin-subspaces. The kinds of subspaces of R^4, sorted by the dimension.

A kind is a pair (k, r): the form has the rank 2k on W, and r is the dimension of the part of W that lies in its
complement. The program lists the pairs with k + r <= 2, builds a subspace of each kind from basis vectors, computes
the complement by linear algebra and asserts its kind, which is (2 - k - r, r).
"""

import numpy as np

from mhb.figlib import figure, style

E = np.eye(4)   # e_1, e_2, f_1, f_2
W = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]], float)


def kind(B):
    """(k, r) for the span of the rows of B."""
    if len(B) == 0:
        return 0, 0
    rank = np.linalg.matrix_rank(B @ W @ B.T)
    return int(rank) // 2, len(B) - int(rank)


def complement(B):
    if len(B) == 0:
        return E
    _, s, v = np.linalg.svd(B @ W)
    return v[len(B):]


def cells(k, r):
    """The cells (row, column) of the subspace: the column 0 is e, the column 1 is f."""
    return {(i, 0) for i in range(k + r)} | {(i, 1) for i in range(k)}


def basis(k, r):
    return np.array([E[i + 2 * j] for i, j in sorted(cells(k, r))]).reshape(-1, 4)


KINDS = [(k, r) for k in range(3) for r in range(3) if k + r <= 2]
assert len(KINDS) == 6
for k, r in KINDS:
    B = basis(k, r)
    assert kind(B) == (k, r) and kind(complement(B)) == (2 - k - r, r) and len(B) + len(complement(B)) == 4

DX, S = 2.15, 0.36
PLACE = {(0, 0): (0, 0), (0, 1): (1, 0), (0, 2): (2, 1.15), (1, 0): (2, -1.15), (1, 1): (3, 0), (2, 0): (4, 0)}
WORDS = {(0, 0): "isotropic,\nsymplectic", (0, 1): "isotropic", (0, 2): "Lagrangian", (1, 0): "symplectic",
         (1, 1): "coisotropic", (2, 0): "coisotropic,\nsymplectic"}

ALT = ("Six small squares of four cells in five columns for the dimensions 0 to 4. The dimension 2 has two of them, "
       "Lagrangian above and symplectic below, each with an arrow back to itself. Double arrows join the dimensions 1 "
       "and 3, and 0 and 4.")


@figure("g16-slin-subspaces", size=(4.8, 2.7), alt=ALT)
def subspaces(c):
    c.view(-0.95, 4 * DX + 0.95, -2.75, 2.75)
    at = {q: (DX * PLACE[q][0], PLACE[q][1]) for q in KINDS}
    for q in KINDS:
        x, y = at[q]
        full = cells(*q)
        for i in range(2):
            for j in range(2):
                x0, y0 = x - S + j * S, y - i * S
                box = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
                if (i, j) in full:
                    c.region(box, color="accent", k=0.5)
                c.polygon(box, color="ink", width=style.AXIS)
        assert PLACE[q][0] == 2 * q[0] + q[1]
        for m, words in enumerate(WORDS[q].split("\n")):
            c.text((x, y - S - 0.22 - 0.3 * m), words, size="footnotesize")
    g = S + 0.12
    c.arrow((at[0, 1][0] + g, 0), (at[1, 1][0] - g, 0), color="accent", both=True)
    a = np.linspace(0, np.pi, 80)
    mid = 2 * DX
    c.path(np.array([mid - mid * np.cos(a), 0.5 + 1.75 * np.sin(a) ** 0.8]).T, color="accent", arrow="<->")
    for q in ((0, 2), (1, 0)):
        x, y = at[q]
        t = np.linspace(-2.45, 2.45, 60)
        c.path(np.array([x + S + 0.3 + 0.24 * np.cos(t), y + 0.24 * np.sin(t)]).T, color="accent", arrow="<->")
    for d in range(5):
        c.text((DX * d, -2.45), rf"$\dim {d}$", size="footnotesize")
