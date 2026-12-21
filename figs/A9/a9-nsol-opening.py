"""A9, Chapter 3, fig:nsol-opening. The shapes of b_3 and of the terms of its derived series.

Four 3 x 3 grids. The shaded cells are the entries that may be nonzero in b_3, in [b_3, b_3], in the next term and in
the last term. The program computes the derived series of b_3 with exact fractions. It checks that each term is the
span of the matrix units of its shaded cells, and that the numbers of cells are 6, 3, 1 and 0.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

N = 3


def unit(i, j):
    return tuple(tuple(Fraction(int((r, c) == (i, j))) for c in range(N)) for r in range(N))


def mul(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(N)) for c in range(N)) for r in range(N))


def bracket(a, b):
    ab, ba = mul(a, b), mul(b, a)
    return tuple(tuple(ab[r][c] - ba[r][c] for c in range(N)) for r in range(N))


def basis(mats):
    """Row reduce the matrices, read as vectors of length N^2, and return a basis of their span."""
    rows = [[x for row in m for x in row] for m in mats]
    out = []
    for v in rows:
        for piv, b in out:
            if v[piv]:
                f = v[piv] / b[piv]
                v = [x - f * y for x, y in zip(v, b)]
        nz = [k for k, x in enumerate(v) if x]
        if nz:
            out.append((nz[0], v))
    return [b for _, b in out]


def cells(vectors):
    """The cells where some vector of the span may be nonzero; the span must be the span of their units."""
    cs = {(k // N, k % N) for v in vectors for k, x in enumerate(v) if x}
    assert len(cs) == len(vectors)
    return cs


B3 = basis([unit(i, j) for i in range(N) for j in range(N) if i <= j])
TERMS = [B3]
while TERMS[-1]:
    mats = [tuple(tuple(v[r * N:(r + 1) * N]) for r in range(N)) for v in TERMS[-1]]
    TERMS.append(basis([bracket(a, b) for a in mats for b in mats]))
SHAPES = [cells(t) for t in TERMS]
assert [len(s) for s in SHAPES] == [6, 3, 1, 0]
assert SHAPES[1] == {(0, 1), (1, 2), (0, 2)} and SHAPES[2] == {(0, 2)}

NAMES = [r"\mathfrak{b}_3", r"[\mathfrak{b}_3, \mathfrak{b}_3]", r"L^{(2)}", r"L^{(3)} = 0"]
ALT = ("Four 3 by 3 grids in a row. The first grid has its six cells on and above the diagonal shaded, for b_3. The "
       "second has the three cells above the diagonal shaded, the third only the top right corner cell, and the "
       "fourth no shaded cell.")

S = 0.3   # the side of a cell


@figure("a9-nsol-opening", size=(FULL, 1.5), panels=4, alt=ALT)
def opening(*panels):
    for c, shape, name in zip(panels, SHAPES, NAMES):
        for r in range(N):
            for col in range(N):
                x0, y0 = col * S, (N - 1 - r) * S
                sq = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
                if (r, col) in shape:
                    c.polygon(sq, fill=tint("accent", 0.65), color="muted", width=0.4)
                else:
                    c.polygon(sq, color="muted", width=0.4)
        c.label((N * S / 2, -0.04), name, pos="below", size="footnotesize")
        c.text((N * S / 2, N * S + 0.1), f"{len(shape)} cell" + ("" if len(shape) == 1 else "s"), pos="above", size="footnotesize")
