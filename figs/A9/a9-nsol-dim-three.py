"""A9, Chapter 3, fig:nsol-dim-three. The Lie algebras of dimension 3 over C, by the dimension of [L, L].

Five columns: dim [L, L] = 0; 1 with [L, L] central; 1 with [L, L] not central; 2; and 3. Each box gives the nonzero
brackets of a basis x, y, z. The program builds each algebra from its brackets with exact fractions, with mu = 3 for
L_mu. It checks the Jacobi identity, the dimensions of [L, L] and of the center Z(L) that tell the columns apart, and
that the basis x/mu, z, y of L_mu has the brackets of L_{1/mu}.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure, tint

MU = Fraction(3)


def algebra(table):
    """The bracket of the algebra with the given brackets of basis vectors 0, 1, 2 (x, y, z), as a function."""
    full = {}
    for (i, j), v in table.items():
        full[(i, j)] = v
        full[(j, i)] = tuple(-a for a in v)

    def br(u, w):
        out = [Fraction(0)] * 3
        for i, j in product(range(3), repeat=2):
            if (i, j) in full and u[i] and w[j]:
                out = [o + u[i] * w[j] * c for o, c in zip(out, full[(i, j)])]
        return tuple(out)
    return br


def rank(vectors):
    rows, r = [list(v) for v in vectors], 0
    for col in range(len(rows[0]) if rows else 0):
        piv = next((k for k in range(r, len(rows)) if rows[k][col]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for k in range(len(rows)):
            if k != r and rows[k][col]:
                f = rows[k][col] / rows[r][col]
                rows[k] = [a - f * b for a, b in zip(rows[k], rows[r])]
        r += 1
    return r


BASIS = [tuple(Fraction(int(i == k)) for i in range(3)) for k in range(3)]
x, y, z = BASIS


def invariants(br):
    for a, b, c in product(BASIS, repeat=3):   # Jacobi
        s = [p + q + r for p, q, r in zip(br(a, br(b, c)), br(b, br(c, a)), br(c, br(a, b)))]
        assert all(t == 0 for t in s)
    derived = rank([br(a, b) for a in BASIS for b in BASIS])
    # Z(L) is the kernel of v -> ([v, x], [v, y], [v, z]), a 3 x 9 matrix of rank 3 - dim Z.
    cols = [sum((list(br(e, b)) for b in BASIS), []) for e in BASIS]
    center = 3 - rank(cols)
    return derived, center


def vec(a, b, c):
    return (Fraction(a), Fraction(b), Fraction(c))


ALGEBRAS = {
    "abelian": {},
    "heisenberg": {(0, 1): vec(0, 0, 1)},
    "r2": {(0, 1): vec(0, 1, 0)},
    "lmu": {(0, 1): vec(0, 1, 0), (0, 2): (Fraction(0), Fraction(0), MU)},
    "jordan": {(0, 1): vec(0, 1, 0), (0, 2): vec(0, 1, 1)},
    "sl2": {(0, 1): vec(0, 2, 0), (0, 2): vec(0, 0, -2), (1, 2): vec(1, 0, 0)},
}
INV = {k: invariants(algebra(t)) for k, t in ALGEBRAS.items()}
assert INV == {"abelian": (0, 3), "heisenberg": (1, 1), "r2": (1, 1), "lmu": (2, 0), "jordan": (2, 0),
               "sl2": (3, 0)}
H, R2 = algebra(ALGEBRAS["heisenberg"]), algebra(ALGEBRAS["r2"])
assert H(x, y) == z and all(H(z, b) == vec(0, 0, 0) for b in BASIS)     # [L, L] = Cz is central
assert R2(x, y) == y                                                     # [L, L] = Cy is not central
LM = algebra(ALGEBRAS["lmu"])
x2, y2, z2 = tuple(a / MU for a in x), z, y                              # the basis x/mu, z, y
assert LM(x2, y2) == y2 and LM(x2, z2) == tuple(a / MU for a in z2)    # brackets of L_{1/mu}

COLS = [
    (r"0", [[r"\text{all } 0"]]),
    (r"1,\ \text{central}", [[r"[x, y] = z"]]),
    (r"1,\ \text{not central}", [[r"[x, y] = y"]]),
    (r"2", [[r"[x, y] = y", r"[x, z] = \mu z", r"L_\mu \cong L_{1/\mu}"], [r"[x, y] = y", r"[x, z] = y + z"]]),
    (r"3", [[r"[x, y] = 2y", r"[x, z] = -2z", r"[y, z] = x"]]),
]
NAMES = [["abelian"], ["Heisenberg"], [r"$[x, y] = y$, plus $\mathbb{C}z$"], [r"$L_\mu$", "Jordan block"],
         [r"$\mathfrak{sl}_2$"]]
ALT = ("Five columns headed dim [L, L] = 0, 1 central, 1 not central, 2 and 3. Column 0: the abelian algebra, all "
       "brackets 0. Column 1 central: the Heisenberg algebra, [x, y] = z. Column 1 not central: [x, y] = y, plus the "
       "central line Cz. Column 2: two boxes, L_mu with [x, y] = y and [x, z] = mu z, where L_mu is isomorphic to "
       "L_{1/mu}, and the Jordan block algebra with [x, y] = y and [x, z] = y + z. Column 3: sl_2, with [x, y] = 2y, "
       "[x, z] = -2z and [y, z] = x.")

CW, GAP, LH = 0.98, 0.08, 0.2


@figure("a9-nsol-dim-three", size=(FULL, 2.4), alt=ALT)
def dimthree(c):
    c.text((-0.05, 0.3), r"$\dim [L, L]$", pos="left", size="footnotesize")
    for k, (head, boxes) in enumerate(COLS):
        x0 = k * (CW + GAP)
        c.label((x0 + CW / 2, 0.3), head, pos="center", size="footnotesize")
        top = 0.05
        for b, lines in enumerate(boxes):
            h = LH * len(lines) + 0.12
            c.rounded_rect(x0, top - h, x0 + CW, top, 0.05, fill=tint("accent", 0.85), color="accent", width=0.5)
            for i, line in enumerate(lines):
                c.label((x0 + CW / 2, top - 0.06 - LH * (i + 0.5)), line, pos="center", size="footnotesize")
            c.text((x0 + CW / 2, top - h - 0.04), NAMES[k][b], pos="below", size="scriptsize")
            top -= h + 0.42
